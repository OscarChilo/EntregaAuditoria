"""Interfaz web de Agente de Auditoría del PIMS-UNSA (diseño v0.9: menú lateral por secciones).

Secciones (menú lateral; la auditoría seleccionada se elige una vez, también en el menú):
  Inicio                  — indicadores, actividad reciente y accesos rápidos
  Ejecutar auditoría      — plan, evidencias y ejecución del agente (SK-02 a SK-04, unas 17 solicitudes);
                            etapas de la ejecución seleccionada
  Resultados              — lista de verificación, planes de acción, seguimiento, registros, versiones, programa
  Revisión del equipo     — decisión por hallazgo con motivo e historial (revision_equipo*.csv)
  Informes y formularios  — informe, FOR-PIMS-10-A3/A4/A5 (borrador o revisado), verificación y descargas
  Evaluar política        — SK-01, una solicitud por evaluación
  Chat                    — preguntas sobre una ejecución guardada; una solicitud por pregunta
  Asistente               — citaciones, recordatorios, evidencias, entrevistas; nada se envía sin aprobación (v0.6)
  Acerca de

Ejecutar en local:  .\\.venv\\Scripts\\python.exe -m streamlit run app.py
La clave se lee de GEMINI_API_KEY (variable de entorno o, en la nube, secretos de Streamlit).
Si se define APP_PASSWORD, la aplicación pide esa contraseña antes de mostrar nada.
"""

import csv
import hmac
import io
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
from datetime import date, datetime, time as dtime, timedelta
from pathlib import Path

import streamlit as st

RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:  # los paquetes del proyecto se importan aunque se lance desde otra carpeta
    sys.path.insert(0, str(RAIZ))
DIR_RES_SK01 = RAIZ / "resultados"
DIR_RES_AGENTE = RAIZ / "resultados_agente"
DIR_SIMULACION = RAIZ / "simulacion" / "documentos"
PLAN_SIMULACION = RAIZ / "simulacion" / "plan_AUD-2026-001.json"
POLITICAS_EJEMPLO = ["UNSA_REAL_Politica_de_privacidad_sitio_web_institucional.pdf", "UNSA_REAL_Politica_de_privacidad_portal_Infounsa.pdf"]

st.set_page_config(page_title="Agente de Auditoría del PIMS-UNSA", page_icon="🛡️", layout="wide")

from agente import presentacion as ui  # noqa: E402

ui.estilos()


# ---------- configuración y acceso ----------

def _secreto(nombre: str) -> str | None:
    if os.environ.get(nombre):
        return os.environ[nombre]
    try:
        # Busca secrets.toml en todas las rutas de Streamlit (local y nube) sin el aviso «No secrets found»
        if not st.secrets.load_if_toml_exists():
            return None
        return st.secrets.get(nombre)
    except Exception:  # sin secrets.toml en local
        return None


clave = _secreto("GEMINI_API_KEY")
if clave:
    os.environ["GEMINI_API_KEY"] = clave
password = _secreto("APP_PASSWORD")
if password and not st.session_state.get("autenticado"):
    st.title("Agente de Auditoría del PIMS-UNSA — acceso")
    intento = st.text_input("Contraseña de la aplicación", type="password")
    if intento and hmac.compare_digest(intento, password):
        st.session_state["autenticado"] = True
        st.rerun()
    elif intento:
        st.error("Contraseña incorrecta.")
    st.stop()

from agente import asistente, chat, evidencias, formularios_pims, medir, revision, ubicar  # noqa: E402
from agente.asistente_datos import NOMBRE_GRUPO, Contexto  # noqa: E402
from agente.auditar import auditar  # noqa: E402
from agente.bd import BD  # noqa: E402
from conexion import correo  # noqa: E402
from conexion.config import MODELOS, MODELO_ACTIVO  # noqa: E402
from motor import vista  # noqa: E402
from motor.evaluar import evaluar  # noqa: E402


# ---------- utilidades ----------

def carpetas(base: Path, excluir_prefijos=("seco",)) -> list[Path]:
    if not base.exists():
        return []
    def orden(p: Path) -> str:
        # la fecha del nombre (AAAAMMDD-HHMMSS): en un clon de git todas tienen la misma fecha de modificación
        m = re.search(r"_(\d{8}-\d{6})_", p.name)
        return m.group(1) if m else datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y%m%d-%H%M%S")
    return sorted([p for p in base.iterdir() if p.is_dir() and not p.name.startswith(excluir_prefijos)
                   and (p / "metadatos.json").exists()], key=orden, reverse=True)


def zip_de(carpeta: Path) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in carpeta.rglob("*"):
            if f.is_file():
                z.write(f, f.relative_to(carpeta.parent))
    return buf.getvalue()


def leer_csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def leer_meta(carpeta: Path) -> dict:
    return json.loads((carpeta / "metadatos.json").read_text(encoding="utf-8"))


def guardar_subidos(archivos, destino: Path) -> Path:
    destino.mkdir(parents=True, exist_ok=True)
    for a in archivos:
        (destino / Path(a.name).name).write_bytes(a.getbuffer())
    return destino


def ruta_politica(nombre: str) -> Path | None:
    for base in (RAIZ / "politicas", RAIZ):
        if (base / nombre).exists():
            return base / nombre
    return None


def selector_modelo(clave_widget: str) -> str:
    opciones = {f"{v} ({k})": v for k, v in MODELOS.items()}
    defecto = next(i for i, v in enumerate(opciones.values()) if v == MODELO_ACTIVO)
    return opciones[st.selectbox("Modelo", list(opciones), index=defecto, key=clave_widget)]


@st.cache_data(show_spinner=False)
def docs_evidencia(carpeta: str) -> list[dict]:
    """Documentos de evidencia (para ubicar las citas); se leen una vez por sesión del servidor."""
    try:
        return evidencias.cargar(Path(carpeta))
    except Exception:  # carpeta ausente o ilegible: las citas quedan «no encontrada»
        return []


def nombre_ejecucion(nombre: str) -> str:
    """ejecucion19_20261209-182804_AUD-2026-001 → Ejecución 19 · 09/12/2026 18:28 · AUD-2026-001"""
    m = re.match(r"([a-z_]*?)(\d+)?_(\d{8})-(\d{4})\d{2}_(.+)$", nombre)
    if not m:
        return nombre
    pref, n, f, h, resto = m.groups()
    etiqueta = f"Ejecución {n}" if pref == "ejecucion" and n else (pref + (n or "")).replace("_", " ").strip().capitalize()
    return f"{etiqueta} · {f[6:]}/{f[4:6]}/{f[:4]} {h[:2]}:{h[2:]} · {resto}"


def hallazgos_de(meta: dict) -> dict:
    h = meta.get("hallazgos") or {}
    return {k: h.get(k, meta.get("conteos", {}).get(k, 0)) for k in ("N", "O", "M")}


def sin_ejecuciones() -> None:
    st.info("Aún no hay ejecuciones del agente. Use **Ejecutar auditoría**.")
    st.button("Ir a Ejecutar auditoría", on_click=ui.ir, args=("Ejecutar auditoría",))


def etapas_de(c: Path, meta: dict) -> list[dict]:
    """Etapas de una ejecución guardada, a partir de sus metadatos (las versiones antiguas no tienen todas)."""
    def e(etapa, actividad, estado, tono="verde"):
        return {"etapa": etapa, "actividad": actividad, "estado": estado, "tono": tono}
    no_incl = "No incluida en esta versión del agente"
    docs = len(meta.get("documentos", []))
    pr = (meta.get("registros") or {}).get("pruebas", {})
    seg = meta.get("seguimiento") or {}
    h = hallazgos_de(meta)
    lotes = meta.get("lotes") or []
    sp = meta.get("segunda_pasada") or {}
    obs = meta.get("observaciones", 0)
    n_h = len(leer_csv(c / "hallazgos.csv"))
    rv = revision.resumen(c, n_h)
    lista = [
        e("EVIDENCIAS", "Lectura de documentos", f"{docs} documentos" + (" + BD-PIMS-UNSA" if meta.get("bd") else "")),
        e("REGISTROS", "Pruebas sobre registros",
          f"{len(pr)} pruebas · {sum(bool(p.get('excepciones')) for p in pr.values())} con excepciones" if pr else no_incl,
          "verde" if pr else "neutral"),
        e("SK-02", "Lista de verificación", f"{meta.get('requisitos', '?')} requisitos · {len(lotes)} lotes"
          + (f" · 2.ª pasada: {sp.get('filas_revisadas', 0)} filas" if sp else "")),
        e("19011 6.7", "Seguimiento de hallazgos anteriores",
          f"{len(seg)} anteriores · {sum(v == 'NO EFICAZ' for v in seg.values())} no eficaces" if seg else no_incl,
          "verde" if seg else "neutral"),
        e("SK-03", "Hallazgos y planes de acción", f"{h['N']} N · {h['O']} O · {h['M']} M"),
        e("SK-04", "Conclusiones e informe", "Informe redactado" if (c / "informe_auditoria.md").exists() else "Sin informe",
          "verde" if (c / "informe_auditoria.md").exists() else "rojo"),
        e("VERIFICACIÓN", "Comprobaciones automáticas", f"{obs} observaciones para revisar", "ambar" if obs else "verde"),
        e("FOR-PIMS-10", "Formularios A3, A4 y A5",
          "Borrador guardado" if (c / "formularios_pims").exists() else "Se generan en Informes", "azul"),
        e("EQUIPO", "Revisión humana", f"{n_h - rv['Pendiente']} de {n_h} hallazgos decididos",
          "verde" if n_h and not rv["Pendiente"] else "ambar"),
    ]
    return lista


# ---------- menú lateral ----------

pagina = ui.menu()
EJECUCIONES = carpetas(DIR_RES_AGENTE)
NOMBRES = [p.name for p in EJECUCIONES]
if st.session_state.get("agente_nuevo") in NOMBRES:  # una ejecución recién terminada pasa a ser la seleccionada
    st.session_state["agente_sel"] = st.session_state.pop("agente_nuevo")
with st.sidebar:
    st.divider()
    if NOMBRES:
        SEL = st.selectbox("Auditoría seleccionada", NOMBRES, key="agente_sel", format_func=nombre_ejecucion)
    else:
        SEL = None
        st.caption("Sin ejecuciones guardadas")
    st.caption(("Gemini: clave configurada" if clave else "Gemini: sin clave (solo consulta)")
               + " · Las propuestas del agente no certifican cumplimiento.")
C = DIR_RES_AGENTE / SEL if SEL else None
if not clave:
    st.warning("No hay clave de Gemini (GEMINI_API_KEY). Puede revisar ejecuciones guardadas, pero no ejecutar "
               "evaluaciones nuevas ni usar el chat.")


# ---------- Inicio ----------

def pagina_inicio():
    ui.cabecera("Agente de Auditoría del PIMS-UNSA",
                "Auditoría interna del PIMS con IA · ISO/IEC 27701:2025 cl. 9.2 · ISO 19011:2026 · Universidad Nacional "
                "de San Agustín de Arequipa · los resultados son propuestas que revisa el equipo auditor")
    b1, b2, b3, _ = st.columns([1, 1, 1, 2])
    b1.button("Ejecutar una auditoría", type="primary", on_click=ui.ir, args=("Ejecutar auditoría",))
    b2.button("Revisar hallazgos", on_click=ui.ir, args=("Revisión del equipo",))
    b3.button("Evaluar una política", on_click=ui.ir, args=("Evaluar política",))
    sk01 = carpetas(DIR_RES_SK01)
    datos = [("Auditorías ejecutadas", len(EJECUCIONES), "Ejecuciones guardadas del agente", "azul"),
             ("Evaluaciones de política", len(sk01), "SK-01 sobre políticas públicas", "neutral")]
    if C:
        meta = leer_meta(C)
        h = hallazgos_de(meta)
        n_h = len(leer_csv(C / "hallazgos.csv"))
        rv = revision.resumen(C, n_h)
        datos += [("Hallazgos propuestos", h["N"] + h["O"] + h["M"], f"{h['N']} N · {h['O']} O · {h['M']} M "
                   "(auditoría seleccionada)", "rojo" if h["N"] else "verde"),
                  ("Pendientes de revisión", rv["Pendiente"], f"de {n_h} hallazgos de la auditoría seleccionada",
                   "ambar" if rv["Pendiente"] else "verde")]
    ui.indicadores(datos)

    col_a, col_b = st.columns([3, 2], gap="medium")
    with col_a:
        with st.container(border=True):
            st.subheader("Actividad reciente")
            eventos = []
            for p in EJECUCIONES:
                m = leer_meta(p)
                h = hallazgos_de(m)
                eventos.append({"titulo": nombre_ejecucion(p.name).split(" · ")[0] + f" · {m['plan']['codigo']}",
                                "detalle": f"Auditoría · agente v{m.get('agente_version', '?')} · "
                                           f"{h['N']} N · {h['O']} O · {h['M']} M", "fecha": m.get("fecha", "")})
                hist = revision.historial(p)
                if hist:
                    eventos.append({"titulo": f"Revisión del equipo · {nombre_ejecucion(p.name).split(' · ')[0]}",
                                    "detalle": f"{hist[0]['Revisor']} · {len(hist)} decisiones registradas",
                                    "fecha": hist[0]["Fecha"]})
            for p in sk01:
                m = leer_meta(p)
                eventos.append({"titulo": "Evaluación de política (SK-01)", "detalle": str(m.get("documento", p.name)),
                                "fecha": m.get("fecha", "")})
            eventos.sort(key=lambda x: x["fecha"] or "", reverse=True)
            ui.actividad(eventos[:6])
    with col_b:
        with st.container(border=True):
            st.subheader("Auditoría seleccionada")
            if not C:
                st.caption("Sin ejecuciones guardadas.")
            else:
                meta = leer_meta(C)
                st.markdown(f"**{meta['plan']['codigo']}** — {meta['plan'].get('nombre', '')}")
                st.caption(f"{nombre_ejecucion(SEL)} · {meta.get('modelo')} · agente v{meta.get('agente_version', '?')}")
                seg = meta.get("seguimiento") or {}
                if seg:
                    st.caption("Seguimiento de la auditoría anterior (ISO 19011 6.7)")
                    ui.insignias_con_codigo([(v, k) for k, v in seg.items()])
                rv = revision.resumen(C, len(leer_csv(C / "hallazgos.csv")))
                st.caption("Revisión del equipo")
                ui.insignias_con_codigo([(k, str(v)) for k, v in rv.items() if v])
                st.button("Ver resultados", on_click=ui.ir, args=("Resultados",))
    st.caption("Flujo: plan (19011 6.3) → evidencias y registros → lista de verificación (SK-02) → hallazgos y planes "
               "(SK-03) → informe (SK-04) → revisión del equipo → formularios FOR-PIMS-10 → seguimiento en la "
               "auditoría siguiente (19011 6.7). El agente propone; el equipo auditor decide y el auditor líder firma.")


# ---------- Ejecutar auditoría ----------

def pagina_ejecutar():
    ui.cabecera("Ejecutar auditoría", "Plan de la auditoría y evidencias. El agente evalúa los documentos y los registros "
                "de la BD-PIMS-UNSA, propone hallazgos y redacta el informe; el equipo auditor revisa después.")
    with st.container(border=True):
        st.subheader("Plan y evidencias")
        plan = json.loads(PLAN_SIMULACION.read_text(encoding="utf-8"))
        origen2 = st.radio("Evidencias", ["Evidencias de demostración (28 documentos simulados + registros de la BD)",
                                          "Subir documentos"], horizontal=True)
        evid = DIR_SIMULACION
        if origen2 == "Subir documentos":
            subidos = st.file_uploader("Documentos de evidencia (.md, .txt, .pdf con texto)", type=["pdf", "txt", "md"],
                                       accept_multiple_files=True)
            evid = guardar_subidos(subidos, Path(tempfile.mkdtemp())) if subidos else None
        c1, c2 = st.columns(2)
        plan["codigo"] = c1.text_input("Código", plan["codigo"])
        plan["nombre"] = c2.text_input("Nombre", plan["nombre"])
        plan["objetivo"] = st.text_input("Objetivo", plan["objetivo"])
        plan["alcance"] = st.text_area("Alcance", plan["alcance"])
        plan["criterios"] = st.text_area("Criterios", plan["criterios"])
        c3, c4 = st.columns(2)
        plan["inicio"] = str(c3.date_input("Inicio", datetime.fromisoformat(plan["inicio"])))
        plan["fin"] = str(c4.date_input("Fin (base de las fechas compromiso)", datetime.fromisoformat(plan["fin"])))
        modelo2 = selector_modelo("modelo_agente")
        st.caption("Cada auditoría hace unas 17 solicitudes a Gemini (SK-02 por lotes, segunda pasada, seguimiento de "
                   "hallazgos anteriores, SK-03 y SK-04) y tarda de 6 a 8 minutos: el agente espera lo necesario para "
                   "no pasar el límite de tokens por minuto. Con las evidencias de demostración, el agente también lee "
                   "la BD-PIMS-UNSA (hallazgos anteriores, versiones, riesgos, incidentes y registros del Anexo A).")
        lanzar = st.button("Ejecutar auditoría", disabled=not (clave and evid), type="primary")
    if lanzar:  # fuera de contenedores plegables: st.status es un expander y Streamlit no admite anidarlos
        with st.status("Ejecutando el agente…", expanded=True) as estado:
            r = auditar(plan, evid, "app", modelo2, aviso=st.write)
            estado.update(label=r["mensaje"], state="complete" if r["ok"] else "error")
        if r["ok"]:
            if evid != DIR_SIMULACION:  # guardar las evidencias subidas junto a la ejecución
                shutil.copytree(evid, r["carpeta"] / "evidencias", dirs_exist_ok=True)
            st.session_state["agente_nuevo"] = r["carpeta"].name
            st.success("Auditoría terminada. Los resultados quedan como borrador para la revisión del equipo.")
            st.button("Ver resultados de esta ejecución", type="primary", on_click=ui.ir, args=("Resultados",))

    if C:
        meta = leer_meta(C)
        st.subheader("Etapas de la auditoría seleccionada")
        st.caption(f"{nombre_ejecucion(SEL)} · {meta.get('modelo')} · agente v{meta.get('agente_version', '?')}")
        etapas = etapas_de(C, meta)
        hechas = sum(e["tono"] in ("verde", "azul", "ambar") for e in etapas)
        st.progress(hechas / len(etapas), text=f"{hechas} de {len(etapas)} etapas con producto guardado")
        ui.etapas(etapas)
        llamadas = meta.get("llamadas") or []
        if llamadas:
            with st.expander(f"Solicitudes a Gemini ({len(llamadas)})"):
                st.dataframe([{"N.°": l.get("n"), "Skill": l.get("skill"), "Lote o tarea": l.get("lote", "—"),
                               "Tokens": (l.get("uso") or {}).get("total"), "Fin": l.get("finish_reason"),
                               "Reintentos": len(l.get("intentos_fallidos") or []), "Error": l.get("error") or "—"}
                              for l in llamadas], use_container_width=True, hide_index=True)
                total = sum((l.get("uso") or {}).get("total") or 0 for l in llamadas)
                st.caption(f"Total: {total:,} tokens".replace(",", "."))


# ---------- Resultados ----------

def pagina_resultados():
    ui.cabecera("Resultados", "Lista de verificación por requisito (cláusulas 4–10 y Anexo A), planes de acción y "
                "pruebas complementarias de la auditoría seleccionada.")
    if not C:
        return sin_ejecuciones()
    meta = leer_meta(C)
    st.caption(f"{nombre_ejecucion(SEL)} · {meta.get('modelo')} · agente v{meta.get('agente_version', '?')} · "
               f"skills {', '.join(f'{k.upper()} v{v}' for k, v in (meta.get('versiones') or {}).items())}")
    filas = leer_csv(C / "lista_verificacion.csv")
    cont = meta.get("conteos", {})
    alertas = sum(f.get("Alerta del verificador", "—") != "—" for f in filas)
    ui.indicadores([("Conformes", cont.get("Conforme", 0), "Requisitos con evidencia", "verde"),
                    ("No conformidades", cont.get("N", 0), "Requisitos (N)", "rojo"),
                    ("Observaciones", cont.get("O", 0), "Requisitos (O)", "ambar"),
                    ("Oport. de mejora", cont.get("M", 0), "Requisitos (M)", "azul"),
                    ("Sin evidencia", cont.get("Sin evidencia", 0), "Sin documento que lo cubra", "neutral"),
                    ("Con alerta", alertas, "Del verificador automático", "ambar" if alertas else "verde")], columnas=6)

    extra = [(n, a) for n, a in (("Seguimiento", "seguimiento.md"), ("Pruebas sobre registros", "pruebas_registros.md"),
                                ("Cambios entre versiones", "comparacion_versiones.md"),
                                ("Programa plurianual", "programa_auditoria.md")) if (C / a).exists()]
    medible = (RAIZ / "simulacion" / "clave" / "clave_simulacion.md").exists() and \
        meta.get("documentos") and meta["documentos"][0]["codigo"].startswith("SIM-PIMS")
    nombres_t = ["Lista de verificación", "Planes de acción"] + [n for n, _ in extra] + \
        (["Precisión del agente"] if medible else [])
    t_lista, t_planes, *t_resto = st.tabs(nombres_t)
    with t_lista:
        q1, q2 = st.columns([3, 1])
        resultados = sorted({f.get("Resultado propuesto", "") for f in filas})
        elegidos = q1.multiselect("Resultado propuesto", resultados, default=resultados, key=f"res_filtro_{SEL}")
        solo_alertas = q2.checkbox("Solo filas con alerta del verificador", key=f"res_alerta_{SEL}")
        visibles = [f for f in filas if f.get("Resultado propuesto", "") in elegidos
                    and (not solo_alertas or f.get("Alerta del verificador", "—") != "—")]
        columnas = ["Código de requisito", "Requisito", "Resultado propuesto", "Alerta del verificador",
                    "Evidencia encontrada"]
        if filas and "Origen del resultado" in filas[0]:  # agente v0.3: segunda pasada y ajuste
            columnas[3:3] = ["Resultado del modelo (1.ª pasada)", "Origen del resultado"]
            sp = meta.get("segunda_pasada", {})
            st.caption(f"Segunda pasada: {sp.get('filas_revisadas', 0)} filas observadas revisadas; "
                       f"{sp.get('cambiaron', 0)} cambiaron de resultado respecto de la primera pasada.")
        st.caption(f"{len(visibles)} de {len(filas)} requisitos")
        st.dataframe([{k: f.get(k, "") for k in columnas} for f in visibles], use_container_width=True, hide_index=True)
        with st.expander("Detalle de elementos y citas"):
            st.dataframe([{k: f.get(k, "") for k in ("Código de requisito", "Elementos (detalle)")} for f in visibles],
                         use_container_width=True, hide_index=True)
    with t_planes:
        st.dataframe(leer_csv(C / "plan_accion.csv"), use_container_width=True, hide_index=True)
    for t, (_, a) in zip(t_resto, extra):  # agente v0.5: BD-PIMS-UNSA
        with t:
            st.markdown((C / a).read_text(encoding="utf-8"))
    if medible:
        with t_resto[-1]:
            st.caption("Compara la ejecución con la clave de vacíos sembrados en la simulación (la clave no se envía "
                       "al agente).")
            if st.button("Medir la precisión del agente con el conjunto de prueba"):
                sys.argv = ["medir", str(C)]
                medir.main()
            if (C / "medicion.md").exists():
                st.markdown((C / "medicion.md").read_text(encoding="utf-8"))


# ---------- Revisión del equipo ----------

def pagina_revision():
    ui.cabecera("Revisión del equipo", "Decida sobre cada hallazgo propuesto: confirmar, reclasificar o descartar. "
                "Reclasificar o descartar exige un motivo. Las propuestas del agente no se modifican y cada decisión "
                "queda en el historial.")
    if not C:
        return sin_ejecuciones()
    meta = leer_meta(C)
    hall = leer_csv(C / "hallazgos.csv")
    if not hall:
        st.info("Esta ejecución no tiene hallazgos propuestos.")
        return
    previa = revision.vigente(C)
    rv = revision.resumen(C, len(hall))
    ui.indicadores([("Hallazgos propuestos", len(hall), f"{meta['plan']['codigo']} · {nombre_ejecucion(SEL).split(' · ')[0]}", "azul"),
                    ("Pendientes", rv["Pendiente"], "Sin decisión del equipo", "ambar" if rv["Pendiente"] else "verde"),
                    ("Confirmados", rv["Confirmado"], "Se mantienen como propuestos", "verde"),
                    ("Reclasificados", sum(v for k, v in rv.items() if k.startswith("Reclasificado")),
                     "Cambian de clasificación", "azul"),
                    ("Descartados", rv["Descartado"], "No pasan al informe revisado", "rojo")], columnas=5)
    t_dec, t_det, t_hist = st.tabs(["Decidir", "Detalle por hallazgo", "Historial de decisiones"])
    with t_dec:
        datos = [{"N.°": h["N.°"], "Clasificación": h["Clasificación"], "Requisitos": h["Requisitos"],
                  "Descripción": h["Descripción"],
                  "Revisión del equipo": previa.get(h["N.°"], {}).get("Revisión del equipo", "Pendiente"),
                  "Nota": previa.get(h["N.°"], {}).get("Nota", "")} for h in hall]
        editado = st.data_editor(
            datos, use_container_width=True, hide_index=True, key=f"rev_{SEL}",
            disabled=["N.°", "Clasificación", "Requisitos", "Descripción"],
            column_config={"Revisión del equipo": st.column_config.SelectboxColumn(options=revision.OPCIONES,
                                                                                   required=True),
                           "Nota": st.column_config.TextColumn("Motivo o nota (obligatorio al reclasificar o descartar)",
                                                               width="large"),
                           "Descripción": st.column_config.TextColumn(width="large")})
        revisor = st.text_input("Nombre de quien revisa", key="rev_revisor")
        if st.button("Guardar revisión del equipo", type="primary", disabled=not revisor.strip()):
            r = revision.guardar(C, editado, revisor)
            if r["faltan_motivo"]:
                st.error("Falta el motivo para: " + ", ".join(r["faltan_motivo"]) + ". No se guardó nada.")
            elif not r["cambios"]:
                st.info("No hay cambios respecto de la revisión guardada.")
            else:
                st.success(f"{r['cambios']} decisión(es) registradas en revision_equipo.csv y en el historial "
                           "(las propuestas del agente no se modifican).")
        st.caption("La versión revisada de los formularios FOR-PIMS-10 (sección Informes y formularios) aplica estas "
                   "decisiones.")
    with t_det:
        elegido = st.selectbox("Hallazgo", [h["N.°"] for h in hall], key=f"rev_det_{SEL}",
                               format_func=lambda n: f"{n} · " + next(h["Clasificación"] for h in hall if h["N.°"] == n)
                               + " · " + next(h["Requisitos"] for h in hall if h["N.°"] == n))
        h = next(x for x in hall if x["N.°"] == elegido)
        dec = previa.get(elegido, {}).get("Revisión del equipo", "Pendiente")
        estados = [h["Clasificación"], dec]
        st.html("<div>" + "".join(ui.insignia(e) for e in estados)
                + (f'<small>Reabre {h["Reabre"]}</small>' if h.get("Reabre", "—") not in ("", "—") else "") + "</div>")
        lista = {f["Código de requisito"]: f for f in leer_csv(C / "lista_verificacion.csv")}
        reqs = re.findall(r"(?:A\.\d+(?:\.\d+)*|\d+(?:\.\d+)+)", h["Requisitos"])[:3]
        st.markdown("**Criterio que evalúa**")
        for req in reqs:
            f = lista.get(req)
            st.markdown(f"- **{h['Requisitos'] if len(reqs) == 1 else req}** ({f.get('Norma', 'ISO/IEC 27701:2025') if f else 'ISO/IEC 27701:2025'})"
                        + (f": {f.get('Requisito', '')}" if f else ""))
        st.markdown("**Qué propone el agente**")
        st.markdown(h["Descripción"])
        st.markdown("**Documento que lo respalda y dónde aparece** · comprobado sin IA contra los documentos")
        ev_dir = C / "evidencias" if (C / "evidencias").exists() else DIR_SIMULACION
        pruebas = {r["Código"]: r for r in leer_csv(C / "pruebas_registros.csv")}
        encontradas = ubicar.citas(h.get("Evidencia", ""))
        if not encontradas:
            ui.cita(h.get("Evidencia", "") or "—", "Evidencia citada por el agente (sin referencia a un documento)")
        for ci in encontradas:
            u = ubicar.ubicar(ci["cita"], ci["codigo"], docs_evidencia(str(ev_dir)), pruebas)
            nota = {"en otro documento": f" · el agente indicó {ci['codigo']}",
                    "no encontrada": " · revise la cita: no aparece así en el documento",
                    "aproximada": " · casi literal (alguna palabra cambiada u omitida)",
                    "falta declarada": " · el agente indica que el documento no contiene el elemento"}.get(u["estado"], "")
            st.html("<div>" + ui.insignia(u["estado"]) + f"<small>{ubicar.etiqueta(u) if u['documento'] else ci['codigo']}"
                    f"{nota}</small></div>")
            if u["fragmento"]:
                ui.cita(u["fragmento"], "Fragmento del documento · " + ubicar.etiqueta(u))
            if ci["cita"]:
                st.caption("Cita del agente: «" + ci["cita"][:300] + "»")
        if not (C / "evidencias").exists() and not meta.get("bd"):
            st.caption("Ejecución anterior al paso D: se compara con los documentos vigentes de la simulación, que "
                       "pueden ser de otra versión.")
        for req in reqs:
            f = lista.get(req)
            if f:
                with st.expander(f"{req} en la lista de verificación"):
                    st.html("<div>" + ui.insignia(f.get("Resultado propuesto", "")) + "</div>")
                    st.markdown(f.get("Evidencia encontrada", ""))
                    st.caption(f.get("Elementos (detalle)", ""))
        plan = next((p for p in leer_csv(C / "plan_accion.csv") if p["Hallazgo"] == elegido), None)
        if plan:
            with st.expander("Plan de acción propuesto"):
                st.markdown("\n".join(f"- **{k}:** {v}" for k, v in plan.items() if k != "Hallazgo"))
        st.markdown("**Historial de este hallazgo**")
        hist = revision.historial(C, elegido)
        if hist:
            st.dataframe(hist, use_container_width=True, hide_index=True)
        else:
            st.caption("Sin decisiones registradas.")
    with t_hist:
        hist = revision.historial(C)
        if hist:
            st.caption(f"{len(hist)} decisiones, de la más reciente a la más antigua. Solo se agregan filas: nada se "
                       "borra ni se sobrescribe.")
            st.dataframe(hist, use_container_width=True, hide_index=True)
            st.download_button("Historial (.csv)", (C / revision.ARCH_HISTORIAL).read_bytes(),
                               f"revision_equipo_historial_{meta['plan']['codigo']}.csv")
        else:
            st.caption("Todavía no hay decisiones registradas para esta ejecución.")


# ---------- Informes y formularios ----------

def pagina_informes():
    ui.cabecera("Informes y formularios", "Informe de auditoría (ISO 19011 6.5), formularios FOR-PIMS-10-A3, A4 y A5 "
                "llenos, verificación automática y descargas para el Sistema PIMS-UNSA.")
    if not C:
        return sin_ejecuciones()
    meta = leer_meta(C)
    t_inf, t_form, t_ver = st.tabs(["Informe de auditoría", "Formularios del PIMS", "Verificación automática"])
    with t_inf:
        st.markdown((C / "informe_auditoria.md").read_text(encoding="utf-8") if (C / "informe_auditoria.md").exists()
                    else "Esta ejecución no tiene informe.")
    with t_form:  # agente v0.8: FOR-PIMS-10-A3, A4 y A5 llenos (procedimiento FOR-PIMS-10 §6.2, 6.8 y 6.10)
        st.caption("Lista de verificación (FOR-PIMS-10-A3), informe (A4) y seguimiento de hallazgos (A5) llenos con "
                   "esta ejecución. El **borrador** contiene las propuestas del agente; la versión **revisada** aplica "
                   "la revisión del equipo. El agente no firma: aprueba el auditor líder.")
        hay_rev = (C / revision.ARCH_VIGENTE).exists()
        tipo_f = st.radio("Versión", ["Borrador del agente", "Revisada por el equipo"], horizontal=True,
                          index=1 if hay_rev else 0, key=f"form_tipo_{SEL}")
        forms = {}
        if tipo_f.startswith("Revisada") and not hay_rev:
            st.info("Primero registre y guarde la revisión en la sección «Revisión del equipo».")
            st.button("Ir a Revisión del equipo", on_click=ui.ir, args=("Revisión del equipo",))
        else:
            try:
                forms = formularios_pims.generar(C, revisado=tipo_f.startswith("Revisada"))
            except Exception as ex:  # ejecuciones antiguas con otro formato
                st.error(f"No se pudieron generar los formularios de esta ejecución: {ex}")
        if forms:
            elegido_f = st.selectbox("Formulario", list(forms), key=f"form_sel_{SEL}")
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                for nombre_f, texto_f in forms.items():
                    z.writestr(nombre_f, texto_f)
            f1, f2 = st.columns(2)
            f1.download_button(f"Descargar {elegido_f}", forms[elegido_f].encode("utf-8"), elegido_f,
                               key=f"form_dl_{SEL}")
            f2.download_button("Los tres formularios (.zip)", buf.getvalue(),
                               f"formularios_PIMS_{meta['plan']['codigo']}_"
                               f"{'revisado' if tipo_f.startswith('Revisada') else 'borrador'}.zip", key=f"form_zip_{SEL}")
            st.markdown(forms[elegido_f])
    with t_ver:
        st.markdown((C / "verificacion.md").read_text(encoding="utf-8") if (C / "verificacion.md").exists() else "—")

    st.subheader("Descargas")
    d1, d2, d3, d4 = st.columns(4)
    if (C / "informe_auditoria.md").exists():
        d1.download_button("Informe de auditoría (.md)", (C / "informe_auditoria.md").read_bytes(),
                           f"informe_{meta['plan']['codigo']}.md", use_container_width=True)
    d2.download_button("Lista de verificación (.csv)", (C / "lista_verificacion.csv").read_bytes(),
                       "lista_verificacion.csv", use_container_width=True)
    d3.download_button("Hallazgos (.csv)", (C / "hallazgos.csv").read_bytes(), "hallazgos.csv", use_container_width=True)
    d4.download_button("Todo (.zip)", zip_de(C), f"{SEL}.zip", use_container_width=True)
    if (C / "carga_BD-PIMS-UNSA.sql").exists():
        st.download_button("Carga en la BD-PIMS-UNSA (.sql, después de la revisión del equipo)",
                           (C / "carga_BD-PIMS-UNSA.sql").read_bytes(), f"carga_{meta['plan']['codigo']}.sql")
    st.caption("Los CSV siguen las columnas del módulo Auditorías del Sistema PIMS-UNSA.")


# ---------- Evaluar política (SK-01) ----------

def pagina_politica():
    ui.cabecera("Evaluar política", "Skill SK-01: revisa una política de privacidad pública frente a los 78 controles "
                "del Anexo A de ISO/IEC 27701:2025.")
    st.markdown(
        "Revisa un documento de privacidad **real y público** (aquí, las políticas publicadas por la UNSA): qué "
        "evidencia contiene, qué falta y qué mejorar. Es lo único del proyecto que trabaja sobre documentos reales; la "
        "auditoría usa la simulación. Sus resultados pueden servir como evidencia de los controles de **información al "
        "titular** (A.1.3.x), que el PIMS registra en la matriz de avisos de privacidad (FOR-PIMS-18). No evalúa el "
        "cumplimiento de la Ley N.° 29733 ni certifica nada.")
    with st.expander("▶ Evaluar una política nueva (1 solicitud a Gemini)", expanded=False):
        origen = st.radio("Documento", ["Política de ejemplo", "Subir un archivo"], horizontal=True, key="sk01_origen")
        archivo = None
        if origen == "Política de ejemplo":
            disponibles = [n for n in POLITICAS_EJEMPLO if ruta_politica(n)]
            elegido = st.selectbox("Política", disponibles) if disponibles else None
            archivo = ruta_politica(elegido) if elegido else None
        else:
            subido = st.file_uploader("PDF con texto, .txt o .md", type=["pdf", "txt", "md"], key="sk01_subida")
            if subido:
                tmp = Path(tempfile.mkdtemp())
                archivo = guardar_subidos([subido], tmp) / subido.name
        e1, e2 = st.columns(2)
        nombre = e1.text_input("Nombre del documento (opcional)")
        fuente = e2.text_input("Fuente (URL o procedencia)", value="no indicada")
        redactar = st.text_area("Texto a ocultar antes del envío (uno por línea; p. ej., nombres de personas)")
        modelo1 = selector_modelo("modelo_sk01")
        st.info("Envíe solo políticas públicas: en el nivel gratuito, Google puede usar el contenido enviado.")
        if st.button("Evaluar (1 solicitud a Gemini)", disabled=not (clave and archivo), type="primary"):
            with st.spinner("Evaluando… (unos 30 segundos)"):
                r = evaluar(str(archivo), nombre or None, fuente, modelo1, redactar.splitlines(), "app")
            (st.success if r["ok"] else st.error)(r["mensaje"])
            if r["ok"]:
                st.session_state["sk01_nuevo"] = r["carpeta"].name
                st.button("Ver la evaluación")  # vuelve a dibujar con la evaluación nueva seleccionada

    ejec = carpetas(DIR_RES_SK01)
    nombres = [p.name for p in ejec]
    if not nombres:
        st.info("Todavía no hay evaluaciones guardadas.")
        return
    if st.session_state.get("sk01_nuevo") in nombres:
        st.session_state["sk01_sel"] = st.session_state.pop("sk01_nuevo")
    ver = st.selectbox("Evaluación guardada", nombres, key="sk01_sel")
    c = DIR_RES_SK01 / ver
    meta = leer_meta(c)
    st.caption(f"**{meta.get('documento')}** · fuente: {meta.get('fuente', 'no indicada')} · "
               f"Skill v{meta.get('skill_version', '0.1')} · {meta.get('modelo')} · {meta.get('fecha', '')[:16]}")
    texto_inf = (c / "informe.md").read_text(encoding="utf-8")
    sec = vista.secciones(texto_inf)
    cuenta = vista.estados(sec["resumen"])
    if cuenta:
        tonos = {"Cumple": "verde", "Cumple parcialmente": "azul", "No evidenciado": "rojo",
                 "No determinado": "ambar", "No aplica": "neutral"}
        ui.indicadores([(est, cuenta.get(est, 0), "controles", tono) for est, tono in tonos.items()], columnas=5)
        st.caption("Controles por estado (de 78). «No determinado» suele ser evidencia interna que una política "
                   "pública no tiene por qué contener: no es un incumplimiento.")
    resultado = next((l for l in (c / "verificacion.md").read_text(encoding="utf-8").splitlines()
                      if l.startswith("**Resultado:**")), "")
    if resultado:
        st.info("Verificación automática: " + resultado.removeprefix("**Resultado:**").strip()
                + " (comprobaciones de forma: no confirman que los estados sean correctos)")
    p1, p2, p3, p4, p5 = st.tabs(["Resumen", "Matriz de controles", "Información al titular",
                                  "Recorrido y limitaciones", "Verificación"])
    with p1:
        st.markdown(vista.sin_tabla_estados(sec["resumen"]) or "—")
        with st.expander("Datos de la evaluación"):
            st.markdown(sec["datos"])
    with p2:
        filas_m = vista.tabla(sec["matriz"])
        if filas_m:
            estados_m = sorted({f.get("Estado", "") for f in filas_m})
            q1, q2 = st.columns([2, 1])
            filtro = q1.multiselect("Estado", estados_m, default=[x for x in estados_m if x not in ("No aplica",)],
                                    key=f"sk01_est_{ver}")
            tabla_q = q2.selectbox("Tabla del Anexo A", ["Todas", "A.1", "A.2", "A.3"], key=f"sk01_tab_{ver}")
            vista_m = [f for f in filas_m if f.get("Estado", "") in filtro
                       and (tabla_q == "Todas" or f.get("Referencia ISO", "").startswith(tabla_q))]
            st.caption(f"{len(vista_m)} de {len(filas_m)} filas (los controles de evidencia interna van agrupados).")
            st.dataframe(vista_m, use_container_width=True, hide_index=True)
        else:
            st.markdown(sec["matriz"] or "—")
    with p3:
        st.caption("Lo que el documento informa al titular, según los ejemplos de B.1.3.3 y B.1.3.4.")
        filas_t = vista.tabla(sec["titular"])
        if filas_t:
            st.dataframe(filas_t, use_container_width=True, hide_index=True)
        else:
            st.markdown(sec["titular"] or "—")
    with p4:
        st.markdown(sec["recorrido"] or "—")
        st.markdown("**Limitaciones**")
        st.markdown(sec["limitaciones"] or "—")
    with p5:
        st.markdown((c / "verificacion.md").read_text(encoding="utf-8"))
    b1, b2, b3 = st.columns(3)
    b1.download_button("Informe (.md)", (c / "informe.md").read_bytes(), f"informe_{ver[:40]}.md", key="sk01_inf")
    b2.download_button("Verificación (.md)", (c / "verificacion.md").read_bytes(), f"verificacion_{ver[:40]}.md",
                       key="sk01_ver_md")
    b3.download_button("Todo (.zip)", zip_de(c), f"{ver}.zip", key="sk01_zip")


# ---------- Chat ----------

def pagina_chat():
    ui.cabecera("Chat", "Preguntas sobre una ejecución guardada. Las respuestas se basan solo en esa ejecución y sus "
                "documentos; las citas se comprueban automáticamente.")
    opciones = {f"Auditoría · {nombre_ejecucion(p.name)}": p for p in EJECUCIONES}
    opciones |= {f"Política (SK-01) · {p.name}": p for p in carpetas(DIR_RES_SK01)}
    if not opciones:
        st.info("No hay ejecuciones guardadas.")
        return
    lista = list(opciones)
    defecto = lista.index(f"Auditoría · {nombre_ejecucion(SEL)}") if SEL else 0
    sel = st.selectbox("Ejecución", lista, index=defecto, key="chat_sel")
    carpeta_chat = opciones[sel]
    evid_chat = carpeta_chat / "evidencias" if (carpeta_chat / "evidencias").exists() else DIR_SIMULACION
    modelo3 = selector_modelo("modelo_chat")
    st.caption("Cada pregunta es una solicitud a Gemini.")
    hist = st.session_state.setdefault(f"hist_{sel}", [])
    for msg in hist:
        with st.chat_message("user" if msg["rol"] == "Usuario" else "assistant"):
            st.markdown(msg["texto"])
            for a in msg.get("avisos", []):
                st.warning(a)
    pregunta = st.chat_input("Pregunte sobre los resultados (p. ej., ¿por qué 7.2 es una no conformidad?)",
                             disabled=not clave)
    if pregunta:
        hist.append({"rol": "Usuario", "texto": pregunta})
        with st.spinner("Consultando…"):
            r = chat.responder(pregunta, carpeta_chat, hist[:-1], modelo3, evid_chat)
        hist.append({"rol": "Asistente", "texto": r["texto"], "avisos": r["avisos"]})
        st.rerun()


# ---------- Asistente del auditor (v0.6) ----------

@st.cache_resource
def bd_pims() -> BD:
    return BD()


EJEMPLOS_ASISTENTE = """
- Cita a los implicados para mañana a las 10:00 en la Oficina de Gestión de la Calidad; que traigan la evidencia de sus planes de acción.
- Cita solo a los que fallaron el viernes a las 3 pm en la sala de reuniones del Rectorado.
- Recuérdales a los responsables los planes de acción que vencen en los próximos 60 días.
- Pide la evidencia que falta, con plazo hasta el 18 de diciembre.
- Prepárame las entrevistas de los implicados.
- ¿Qué acciones están vencidas y quién es responsable?
- Convoca la reunión de cierre el lunes a las 9:00 en la sala de reuniones del Rectorado.
- Manda las no conformidades a Acciones Correctivas.
- Prepárame un resumen para el Rector.
- Revisa las respuestas de los implicados.
- Revisa la competencia e imparcialidad del equipo auditor.
"""

def pagina_asistente():
    ui.cabecera("Asistente del auditor", "Tareas de la auditoría en lenguaje natural; nada se envía sin su aprobación.")
    st.caption("Pídale tareas de la auditoría en lenguaje natural. El asistente obtiene los destinatarios y sus "
               "hallazgos de la BD-PIMS-UNSA (no los inventa), redacta un correo distinto según la situación de cada "
               "persona y **no envía nada sin su aprobación**. Solo acepta direcciones "
               f"@{correo.DOMINIO_PERMITIDO}; los correos se guardan como .eml"
               + (" y se entregan a Mailpit (http://localhost:8025)." if correo.smtp_disponible() else
                  " (Mailpit no está activo: ver README)."))
    ejecs = {p.name: p for p in carpetas(DIR_RES_AGENTE) if (p / "seguimiento.csv").exists()}
    if not ejecs:
        st.info("Se necesita una ejecución del agente v0.5 o posterior (con seguimiento de hallazgos).")
    else:
        a1, a2, a3 = st.columns([2, 1, 1])
        lista_a = list(ejecs)
        sel_a = a1.selectbox("Ejecución de la auditoría", lista_a, key="asis_ej", format_func=nombre_ejecucion,
                             index=lista_a.index(SEL) if SEL in lista_a else 0)
        firmante = a2.text_input("Su nombre (firma los correos)", key="asis_firmante")
        cargo_f = a3.text_input("Su cargo", value="Auditor(a) interno(a)", key="asis_cargo")
        b1, b2 = st.columns([2, 1])
        with b1:
            modelo_a = selector_modelo("modelo_asis")
        usar_ia = b2.toggle("Usar Gemini", value=bool(clave), disabled=not clave,
                            help="Sin Gemini, la instrucción se interpreta con reglas y los correos usan los textos "
                                 "de respaldo de cada plantilla.")
        llm = asistente.Gemini() if usar_ia else None
        asign = st.session_state.setdefault(f"asis_asign_{sel_a}", {})
        ctx_a = Contexto(ejecs[sel_a], bd=bd_pims(), asignaciones=asign)
        hoy = date.today()
        with st.expander("Ejemplos de instrucciones"):
            st.markdown(EJEMPLOS_ASISTENTE)
        instr = st.text_area("Instrucción", key="asis_instr", height=80,
                             placeholder="Cita a los implicados para mañana a las 10:00 en la Oficina de Gestión de la "
                                         "Calidad; que traigan la evidencia de sus planes de acción")
        if st.button("Interpretar", disabled=not instr.strip()):
            with st.spinner("Interpretando…"):
                st.session_state["asis_interp"] = asistente.interpretar(instr, ctx_a, hoy, modelo_a, llm)
            st.session_state.pop("asis_lote", None)
        it = st.session_state.get("asis_interp")
        if it:
            nombres_acc = {"citar_implicados": "Citar a los implicados", "recordar_planes": "Recordar planes de acción",
                           "pedir_evidencia": "Pedir evidencia faltante", "preparar_entrevistas": "Preparar entrevistas",
                           "consultar": "Consulta", "convocar_reunion": "Convocar reunión de apertura o cierre",
                           "derivar_no_conformidades": "Derivar no conformidades a Acciones Correctivas",
                           "resumen_direccion": "Resumen ejecutivo para la dirección",
                           "revisar_respuestas": "Revisar las respuestas recibidas (Mailpit)",
                           "revisar_equipo_auditor": "Revisar competencia e imparcialidad del equipo auditor"}
            st.markdown(f"**Entendí:** {nombres_acc.get(it['accion'], '—')} · interpretado por "
                        f"{'Gemini (function calling)' if it['origen'] == 'modelo' else 'reglas (sin IA)'}")
            for av in it["avisos"]:
                st.warning(av)
            if it["texto"]:
                st.info(it["texto"])
            if it["accion"]:
                p = dict(it["params"])
                with st.form("asis_params"):
                    st.caption("Revise y corrija los datos antes de preparar los borradores.")
                    if it["accion"] == "citar_implicados":
                        c1, c2, c3 = st.columns(3)
                        f_ = c1.date_input("Fecha", value=date.fromisoformat(p["fecha"]) if p.get("fecha")
                                           else hoy + timedelta(days=1), min_value=hoy, format="YYYY-MM-DD")
                        h_ = c2.time_input("Hora", value=dtime.fromisoformat(p["hora"]) if p.get("hora")
                                           else dtime(10, 0))
                        l_ = c3.text_input("Lugar", value=p.get("lugar", ""))
                        t_ = st.text_input("Qué deben traer", value=p.get("que_traer", ""))
                        n_ = st.text_input("Nota para los citados", value=p.get("nota", ""))
                        g_ = st.multiselect("Grupos", ["advertencia", "atencion", "felicitacion", "informativo"],
                                            default=p.get("grupos") or [], help="Vacío = todos los implicados")
                        i_ = st.text_input("Convocar además (cargos separados por «;»)",
                                           value="; ".join(p.get("incluir_cargos", [])))
                        p.update(fecha=f_.isoformat(), hora=h_.strftime("%H:%M"), lugar=l_.strip(),
                                 que_traer=t_.strip(), nota=n_.strip(), grupos=g_,
                                 incluir_cargos=[x.strip() for x in i_.split(";") if x.strip()])
                    elif it["accion"] == "recordar_planes":
                        c1, c2 = st.columns(2)
                        p["dias"] = c1.number_input("Horizonte (días desde hoy)", 0, 365, int(p.get("dias", 30)))
                        p["solo_vencidas"] = c2.checkbox("Solo las vencidas", value=bool(p.get("solo_vencidas")))
                    elif it["accion"] == "pedir_evidencia":
                        p["plazo_respuesta"] = st.date_input(
                            "Plazo de respuesta", value=date.fromisoformat(p["plazo_respuesta"]), min_value=hoy,
                            format="YYYY-MM-DD").isoformat()
                    elif it["accion"] == "preparar_entrevistas":
                        x_ = st.text_input("Cargos a entrevistar (separados por «;»; vacío = todos)",
                                           value="; ".join(p.get("cargos", [])))
                        p["cargos"] = [x.strip() for x in x_.split(";") if x.strip()]
                    elif it["accion"] == "consultar":
                        p["pregunta"] = st.text_area("Pregunta", value=p.get("pregunta", ""))
                    elif it["accion"] == "convocar_reunion":
                        c0, c1, c2, c3 = st.columns(4)
                        tp_ = c0.selectbox("Reunión", ["apertura", "cierre"],
                                           index=1 if p.get("tipo") == "cierre" else 0)
                        f_ = c1.date_input("Fecha", value=date.fromisoformat(p["fecha"]) if p.get("fecha")
                                           else hoy + timedelta(days=1), min_value=hoy, format="YYYY-MM-DD")
                        h_ = c2.time_input("Hora", value=dtime.fromisoformat(p["hora"]) if p.get("hora")
                                           else dtime(10, 0))
                        l_ = c3.text_input("Lugar", value=p.get("lugar", ""))
                        i_ = st.text_input("Convocar además (cargos separados por «;»)",
                                           value="; ".join(p.get("incluir_cargos", [])))
                        p.update(tipo=tp_, fecha=f_.isoformat(), hora=h_.strftime("%H:%M"), lugar=l_.strip(),
                                 incluir_cargos=[x.strip() for x in i_.split(";") if x.strip()])
                    elif it["accion"] == "derivar_no_conformidades":
                        c1, c2 = st.columns(2)
                        p["incluir_observaciones"] = c1.checkbox("Incluir también las observaciones",
                                                                 value=bool(p.get("incluir_observaciones")))
                        p["destinatario"] = c2.text_input("Destinatario (cargo; vacío = responsable del registro "
                                                          "de no conformidades)", value=p.get("destinatario", ""))
                    elif it["accion"] == "resumen_direccion":
                        p["destinatario"] = st.text_input("Destinatario (cargo)", value=p.get("destinatario") or
                                                          "Rector")
                    elif it["accion"] == "revisar_respuestas":
                        st.caption("Lee de Mailpit las respuestas enviadas a " + correo.REMITENTE +
                                   " y registra las necesidades como propuesta de derivación.")
                    elif it["accion"] == "revisar_equipo_auditor":
                        st.caption("Compara la unidad de cada auditor con las áreas auditadas y sus capacitaciones "
                                   "registradas (ISO 19011:2026 cl. 7; ISO/IEC 27701:2025 9.2.2).")
                    listo = st.form_submit_button("Preparar", type="primary", disabled=not firmante.strip())
                if not firmante.strip():
                    st.caption("Escriba su nombre arriba: usted firma y aprueba los correos.")
                if listo:
                    p, faltan = asistente.validar(it["accion"], p, hoy)
                    if faltan:
                        st.error("Falta: " + ", ".join(faltan))
                    else:
                        st.session_state["asis_ultimo"] = dict(it, params=p)
                        with st.spinner("Preparando…"):
                            lote = asistente.preparar(st.session_state["asis_ultimo"], ctx_a, hoy, firmante,
                                                      cargo_f, modelo_a, llm)
                            st.session_state["asis_lote"] = str(asistente.guardar_lote(lote))
                        st.rerun()

        if st.session_state.get("asis_lote"):
            carpeta_l = Path(st.session_state["asis_lote"])
            lote = json.loads((carpeta_l / "lote.json").read_text(encoding="utf-8"))
            st.divider()
            st.markdown(f"**Lote** `{carpeta_l.name}` · modelo: {lote['modelo']}")
            for av in lote["avisos"]:
                st.warning(av)
            if lote["respuesta"]:
                st.markdown(lote["respuesta"])
            if lote["documento"]:
                st.markdown(lote["documento"])
                nombre_doc = lote.get("documento_nombre") or "documento.md"
                st.download_button(f"Descargar {nombre_doc}", lote["documento"].encode("utf-8"), nombre_doc)
            for nombre_ad, texto_ad in (lote.get("archivos") or {}).items():
                if nombre_ad != lote.get("documento_nombre"):
                    st.download_button(f"Descargar {nombre_ad}", texto_ad.encode("utf-8"), nombre_ad)
            if lote.get("adjuntar"):
                st.caption("Se adjunta a los correos: " + ", ".join(lote["adjuntar"]))
            if lote["sin_resolver"]:
                st.warning(f"{len(lote['sin_resolver'])} ítem(s) con un responsable que no se pudo identificar sin "
                           "adivinar. Asígnelos o quedarán fuera:")
                opciones_u = {"— (dejar fuera)": None} | {f"{u['cargo']} — {u['nombre']}": u["id"]
                                                           for u in ctx_a.activos}
                cargos_sr = sorted({s["responsable"] for s in lote["sin_resolver"]})
                for cg in cargos_sr:
                    cods = ", ".join(s["codigo"] for s in lote["sin_resolver"] if s["responsable"] == cg)
                    st.selectbox(f"«{cg}» ({cods})", list(opciones_u), key=f"asis_sr_{cg}")
                if st.button("Aplicar asignaciones y volver a preparar", disabled=not firmante.strip()):
                    for cg in cargos_sr:
                        uid = opciones_u[st.session_state[f"asis_sr_{cg}"]]
                        if uid:
                            asign[cg] = uid
                    ctx_a = Contexto(ejecs[sel_a], bd=bd_pims(), asignaciones=asign)
                    with st.spinner("Preparando…"):
                        lote_n = asistente.preparar(st.session_state["asis_ultimo"], ctx_a, hoy, firmante, cargo_f,
                                                    modelo_a, llm)
                        st.session_state["asis_lote"] = str(asistente.guardar_lote(lote_n))
                    st.rerun()
            if lote["borradores"]:
                st.dataframe([{"Grupo": NOMBRE_GRUPO.get(b["grupo"], b["grupo"]), "Cargo": b["cargo"],
                               "Para": b["para"], "Códigos": len(b["codigos"]), "Texto": b["origen_texto"],
                               "Avisos": len(b["avisos"]), "Estado": b["estado"]} for b in lote["borradores"]],
                             use_container_width=True, hide_index=True)
                ediciones, elegidos = {}, []
                for b in lote["borradores"]:
                    pend = b["estado"] == "borrador"
                    with st.expander(f"{NOMBRE_GRUPO.get(b['grupo'], b['grupo'])} · {b['cargo']} — {b['estado']}"):
                        st.caption(f"Para: {b['nombre']} <{b['para']}> · responsable registrado: "
                                   f"{'; '.join(b['cargos_registrados'])} ({b['resolucion']}) · texto: "
                                   f"{b['origen_texto']}")
                        for av in b["avisos"]:
                            st.warning(av)
                        k = f"asis_{carpeta_l.name}_{b['id']}"
                        inc = st.checkbox("Incluir en el envío", value=pend, disabled=not pend, key=k + "_inc")
                        asunto_e = st.text_input("Asunto", value=b["asunto"], disabled=not pend, key=k + "_as")
                        cuerpo_e = st.text_area("Cuerpo", value=b["cuerpo"], height=360, disabled=not pend,
                                                key=k + "_cu")
                        if pend and inc:
                            elegidos.append(b["id"])
                            if asunto_e != b["asunto"] or cuerpo_e != b["cuerpo"]:
                                ediciones[b["id"]] = {"asunto": asunto_e, "cuerpo": cuerpo_e}
                if st.button(f"Aprobar y enviar los seleccionados ({len(elegidos)})", type="primary",
                             disabled=not (elegidos and firmante.strip())):
                    r = asistente.aprobar(carpeta_l, elegidos, firmante, ediciones)
                    st.session_state["asis_res"] = (f"{len(r['guardados'])} correo(s) aprobados y guardados como .eml"
                                                    + (f"; {r['smtp']} entregados a Mailpit" if r["smtp"] else "")
                                                    + (f". Bloqueados: {r['bloqueados']}" if r["bloqueados"] else "")
                                                    + (f". Error SMTP: {r['error_smtp']}" if r["error_smtp"] else ""))
                    st.rerun()
                if st.session_state.get("asis_res"):
                    st.success(st.session_state.pop("asis_res"))
                if (carpeta_l / "enviados").exists():
                    st.download_button("Correos aprobados (.zip de .eml)", zip_de(carpeta_l / "enviados"),
                                       f"{carpeta_l.name}_correos.zip")

        with st.expander("Registrar la respuesta de un implicado («¿qué necesita para cumplir?»)"):
            st.caption("La necesidad se clasifica sin IA y queda como propuesta de derivación: a Acciones Correctivas "
                       "(plan de acción) o a Capacitación. El Agente de Auditoría no escribe en las tablas de otros "
                       "agentes.")
            imp_a = ctx_a.implicados()["personas"]
            if imp_a:
                quien = st.selectbox("Implicado", [f"{p['cargo']} ({NOMBRE_GRUPO[p['grupo']]})" for p in imp_a],
                                     key="asis_nec_quien")
                pq = imp_a[[f"{p['cargo']} ({NOMBRE_GRUPO[p['grupo']]})" for p in imp_a].index(quien)]
                hs = st.multiselect("Hallazgos a los que responde", pq["codigos"], default=pq["codigos"][:1],
                                    key="asis_nec_h")
                resp = st.text_area("Respuesta recibida", key="asis_nec_txt")
                if st.button("Registrar", disabled=not (resp.strip() and firmante.strip())):
                    fila = asistente.registrar_necesidad(ctx_a.auditoria, hs, pq["cargo"], resp, firmante)
                    st.success(f"Registrado · {fila['Categorías']} → {fila['Derivar a']}")
            nec = leer_csv(asistente.DIR_SALIDA / asistente.ARCH_NECESIDADES)
            if nec:
                st.dataframe(nec, use_container_width=True, hide_index=True)


# ---------- Acerca de ----------

def pagina_acerca():
    ui.cabecera("Acerca de", "Qué hace el agente y qué cuidar antes de usar sus resultados.")
    st.markdown("""
**Qué hace**

- **Ejecutar auditoría:** verifica los documentos de evidencia del PIMS y los registros de la BD-PIMS-UNSA frente a las
  cláusulas 4–10 y los controles del Anexo A, hace el seguimiento de los hallazgos de la auditoría anterior (ISO 19011
  6.7), propone hallazgos (no conformidad, observación, oportunidad de mejora) y planes de acción en el formato del
  módulo Auditorías del Sistema PIMS-UNSA, y redacta las conclusiones del informe.
- **Revisión del equipo:** el equipo confirma, reclasifica o descarta cada hallazgo, con motivo; cada decisión queda en
  un historial y la versión revisada de los formularios FOR-PIMS-10-A3, A4 y A5 la aplica.
- **Evaluar política:** revisa una política de privacidad publicada frente a los 78 controles del Anexo A de
  ISO/IEC 27701:2025 e identifica posibles vacíos documentales, con cita y ubicación de cada evidencia.
- **Chat:** responde preguntas sobre una ejecución guardada, con citas verificadas automáticamente.
- **Asistente:** a partir de una instrucción («cita a los implicados mañana a las 10 en…»), prepara correos distintos
  según la situación de cada responsable, recordatorios de planes de acción, solicitudes de evidencia y guías de
  entrevista. Los destinatarios salen de la BD-PIMS-UNSA; el auditor revisa, edita y aprueba antes de cualquier envío
  (simulado).

**Antes de usar los resultados**

- Son propuestas: el equipo auditor revisa y registra su decisión sobre cada hallazgo; el auditor líder firma.
- La herramienta evalúa documentos y registros; no reemplaza entrevistas ni pruebas en campo. No certifica
  cumplimiento ni es asesoría legal.
- El servicio de IA configurado (`gemini-3.5-flash-lite`, nivel gratuito) puede usar el contenido enviado: envíe solo
  documentos públicos o de prueba, y oculte los nombres de personas.
- Las evidencias de demostración son documentos simulados.

**Diseño de la interfaz (v0.9):** menú lateral, tarjetas de indicadores, insignias y etapas adaptados de la propuesta
alternativa del equipo.
""")


# ---------- despacho ----------

{"Inicio": pagina_inicio, "Ejecutar auditoría": pagina_ejecutar, "Resultados": pagina_resultados,
 "Revisión del equipo": pagina_revision, "Informes y formularios": pagina_informes, "Evaluar política": pagina_politica,
 "Chat": pagina_chat, "Asistente": pagina_asistente, "Acerca de": pagina_acerca}[pagina]()
