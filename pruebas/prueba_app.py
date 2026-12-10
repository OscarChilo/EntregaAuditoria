"""Prueba de humo de la interfaz (app.py, diseño v0.9 con menú lateral) sin red y sin Gemini.

Usa streamlit.testing.v1.AppTest: recorre el acceso con contraseña y todas las secciones del menú, cambia de
ejecución, de origen de evidencias y de formulario, y comprueba que no haya excepciones. No pulsa botones que llamen a
Gemini, salvo «Ejecutar auditoría» con la función auditar reemplazada por una simulada. La revisión del equipo se
prueba sobre una copia temporal de una ejecución (no toca resultados_agente/).

Ejecutar:  .\\.venv\\Scripts\\python.exe -X utf8 pruebas\\prueba_app.py
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
os.chdir(RAIZ)
sys.path.insert(0, str(RAIZ))
os.environ["GEMINI_API_KEY"] = "clave-falsa-de-prueba"  # habilita los botones; ninguno llama a Gemini aquí
os.environ["APP_PASSWORD"] = "prueba"

from streamlit.testing.v1 import AppTest  # noqa: E402

from agente.presentacion import PAGINAS  # noqa: E402

ok = fallas = 0


def comprobar(cond: bool, texto: str) -> None:
    global ok, fallas
    if cond:
        ok += 1
    else:
        fallas += 1
        print("FALLA:", texto)


def sin_excepciones(at: AppTest, paso: str) -> None:
    comprobar(not at.exception, f"{paso}: {[e.value for e in at.exception][:2]}")


def ir(at: AppTest, pagina: str) -> AppTest:
    next(r for r in at.radio if r.key == "pagina").set_value(pagina).run()
    sin_excepciones(at, f"sección {pagina}")
    return at


def html(at: AppTest) -> str:
    return " ".join(str(getattr(e, "proto", "")) for e in at.get("html"))


at = AppTest.from_file(str(RAIZ / "app.py"), default_timeout=120).run()
sin_excepciones(at, "inicio")
comprobar(any("acceso" in t.value for t in at.title), "pide la contraseña")
at.text_input[0].input("incorrecta").run()
comprobar(any("incorrecta" in e.value for e in at.error), "rechaza una contraseña incorrecta")
at.text_input[0].input("prueba").run()
sin_excepciones(at, "acceso")
comprobar(not any("No hay clave" in w.value for w in at.warning), "lee la clave")

# menú lateral con las nueve secciones; Inicio con indicadores y actividad
nav = next((r for r in at.radio if r.key == "pagina"), None)
comprobar(nav is not None and tuple(nav.options) == PAGINAS, "menú lateral con las secciones")
comprobar(nav is not None and nav.value == "Inicio", "abre en Inicio")
comprobar("pims-kpi" in html(at) and "Auditorías ejecutadas" in html(at), "Inicio: tarjetas de indicadores")
comprobar("pims-actividad" in html(at), "Inicio: actividad reciente")

# selector global de la auditoría: la más reciente primero (por la fecha del nombre, no por la del archivo)
sel = next((s for s in at.selectbox if s.key == "agente_sel"), None)
comprobar(sel is not None, "selector de la auditoría en el menú lateral")
if sel is not None and sel.options:
    fechas = [o.split("_")[1] for o in sel.options if o.count("_") >= 2]
    comprobar(fechas == sorted(fechas, reverse=True), "ejecuciones ordenadas de la más reciente a la más antigua")
    comprobar(sel.format_func(sel.options[0]).startswith("Ejecución "), "nombre legible de la ejecución")

# todas las secciones con la ejecución más reciente y con una antigua (formato anterior)
for pagina in PAGINAS:
    ir(at, pagina)
ir(at, "Ejecutar auditoría")
comprobar("pims-etapas" in html(at), "Ejecutar auditoría: etapas de la ejecución seleccionada")
ir(at, "Resultados")
comprobar(any("Lista de verificación" == t.label for t in at.tabs), "Resultados: lista de verificación")
comprobar(any("Seguimiento" == t.label for t in at.tabs), "Resultados: seguimiento 19011 6.7")
if sel is not None and len(sel.options) > 1:
    for opcion in (sel.options[1], sel.options[-1]):
        next(s for s in at.selectbox if s.key == "agente_sel").select(opcion).run()
        sin_excepciones(at, f"ver {opcion}")
        for pagina in ("Inicio", "Ejecutar auditoría", "Resultados", "Revisión del equipo", "Informes y formularios"):
            ir(at, pagina)
    next(s for s in at.selectbox if s.key == "agente_sel").select(sel.options[0]).run()

# Informes y formularios (agente v0.8)
ir(at, "Informes y formularios")
comprobar("Formularios del PIMS" in [t.label for t in at.tabs], "pestaña Formularios del PIMS")
sel_f = next((s for s in at.selectbox if s.label == "Formulario"), None)
comprobar(sel_f is not None and len(sel_f.options) == 3, "tres formularios FOR-PIMS para elegir")
if sel_f is not None:
    for opcion in sel_f.options:
        sel_f.select(opcion).run()
        sin_excepciones(at, f"ver {opcion}")
        comprobar(any(opcion.split("_")[0] in m.value for m in at.markdown), f"vista previa de {opcion.split('_')[0]}")
        sel_f = next(s for s in at.selectbox if s.label == "Formulario")

# Evaluar política (SK-01): el resultado guardado se ve en pantalla
ir(at, "Evaluar política")
for p in ("Resumen", "Matriz de controles", "Información al titular", "Recorrido y limitaciones", "Verificación"):
    comprobar(p in [t.label for t in at.tabs], f"SK-01: pestaña {p}")
comprobar("Cumple parcialmente" in html(at), "SK-01: conteo por estado")
from motor import vista  # noqa: E402
inf = next(RAIZ.glob("resultados/ejecucion_guardada_*/informe.md")).read_text(encoding="utf-8")
sec = vista.secciones(inf)
comprobar(len(vista.tabla(sec["matriz"])) >= 30 and vista.estados(sec["resumen"]).get("Cumple", 0) > 0,
          "SK-01: la matriz y los estados se leen del informe")
comprobar(sum(vista.estados(sec["resumen"]).values()) == 78, "SK-01: los estados suman los 78 controles")
est = next((m for m in at.multiselect if m.label == "Estado"), None)
if est is not None:
    est.set_value(["Cumple"]).run()
    sin_excepciones(at, "SK-01: filtrar la matriz")

# Ejecutar auditoría: cambiar el origen de las evidencias
ir(at, "Ejecutar auditoría")
radio = next((r for r in at.radio if "Subir documentos" in r.options), None)
comprobar(radio is not None, "origen de las evidencias")
if radio is not None:
    radio.set_value("Subir documentos").run()
    sin_excepciones(at, "subir documentos")
    next(r for r in at.radio if "Subir documentos" in r.options).set_value(radio.options[0]).run()

# Accesos rápidos de Inicio
ir(at, "Inicio")
next(b for b in at.button if b.label == "Revisar hallazgos").click().run()
comprobar(next(r for r in at.radio if r.key == "pagina").value == "Revisión del equipo", "acceso rápido a la revisión")


def app_con(codigo_previo: str) -> AppTest:
    """Ejecuta app.py tras un código previo (reemplazos), sin pasar por la contraseña."""
    a = AppTest.from_string(f"""
import sys
sys.path.insert(0, {str(RAIZ)!r})
{codigo_previo}
from pathlib import Path
ruta = {str(RAIZ / 'app.py')!r}
exec(compile(Path(ruta).read_text(encoding="utf-8"), ruta, "exec"), {{"__file__": ruta, "__name__": "__main__"}})
""", default_timeout=120)
    a.session_state["autenticado"] = True
    return a


# «Ejecutar auditoría» con auditar simulada: st.status no puede quedar dentro de un expander
at2 = app_con('import agente.auditar as m\nfrom pathlib import Path as _P\n'
              'm.auditar = lambda *a, **k: {"ok": False, "mensaje": "simulada", "carpeta": _P(".")}')
at2.session_state["pagina"] = "Ejecutar auditoría"
at2.run()
boton = next((b for b in at2.button if b.label == "Ejecutar auditoría"), None)
comprobar(boton is not None, "botón Ejecutar auditoría")
if boton is not None:
    boton.click().run()
    sin_excepciones(at2, "ejecutar auditoría (simulada)")

# Revisión del equipo sobre una copia temporal de la ejecución más reciente
tmp = Path(tempfile.mkdtemp())
try:
    origen = sorted((RAIZ / "resultados_agente").glob("ejecucion19_*"))[0]
    shutil.copytree(origen, tmp / "resultados_agente" / origen.name, ignore=shutil.ignore_patterns("llamadas"))
    for f in ("revision_equipo.csv", "revision_equipo_historial.csv"):
        (tmp / "resultados_agente" / origen.name / f).unlink(missing_ok=True)
    # se apunta la app a la carpeta temporal reemplazando DIR_RES_AGENTE antes de ejecutar
    at3 = AppTest.from_string(f"""
import sys
sys.path.insert(0, {str(RAIZ)!r})
from pathlib import Path
ruta = {str(RAIZ / 'app.py')!r}
destino = {str(tmp / "resultados_agente")!r}
src = Path(ruta).read_text(encoding="utf-8").replace('DIR_RES_AGENTE = RAIZ / "resultados_agente"',
                                                      "DIR_RES_AGENTE = Path(" + repr(destino) + ")")
exec(compile(src, ruta, "exec"), {{"__file__": ruta, "__name__": "__main__"}})
""", default_timeout=120)
    at3.session_state["autenticado"] = True
    at3.session_state["pagina"] = "Revisión del equipo"
    at3.run()
    sin_excepciones(at3, "revisión: abrir")
    comprobar(len(at3.title) > 0, "revisión: la app se ejecutó")
    comprobar(any(t.label == "Historial de decisiones" for t in at3.tabs), "revisión: pestaña de historial")
    comprobar("Pendientes" in html(at3), "revisión: indicadores")
    comprobar(any(b.label == "Guardar revisión del equipo" for b in at3.button), "revisión: botón guardar")
    det = next(s_ for s_ in at3.selectbox if s_.label == "Hallazgo")
    det.select("HAL-2026-004").run()
    sin_excepciones(at3, "revisión: detalle de un hallazgo")
    comprobar("Literal, en otro documento" in html(at3) and "SIM-PIMS-05 v3.1 · § 6. Riesgo residual" in html(at3),
              "detalle: documento, versión y sección comprobados sin IA")
    comprobar(any("Criterio que evalúa" in m.value for m in at3.markdown), "detalle: criterio que evalúa")
    # el guardado y el historial se prueban con el módulo (data_editor no se puede editar desde AppTest)
    from agente import revision  # noqa: E402
    carpeta = tmp / "resultados_agente" / origen.name
    import csv  # noqa: E402
    hall = list(csv.DictReader((carpeta / "hallazgos.csv").open(encoding="utf-8-sig")))
    filas = [{"N.°": h["N.°"], "Clasificación": h["Clasificación"], "Revisión del equipo": "Pendiente", "Nota": ""}
             for h in hall]
    filas[0]["Revisión del equipo"] = "Descartado"
    r = revision.guardar(carpeta, filas, "Revisora de prueba")
    comprobar(r["faltan_motivo"] == [hall[0]["N.°"]] and not (carpeta / "revision_equipo.csv").exists(),
              "revisión: descartar sin motivo no guarda nada")
    filas[0]["Nota"] = "Duplicado de otro hallazgo"
    filas[1]["Revisión del equipo"] = "Confirmado"
    r = revision.guardar(carpeta, filas, "Revisora de prueba")
    comprobar(r["cambios"] == 2, "revisión: dos decisiones registradas")
    filas[1]["Revisión del equipo"] = "Reclasificado a O"
    filas[1]["Nota"] = "La evidencia muestra cumplimiento parcial"
    r = revision.guardar(carpeta, filas, "Otro revisor")
    comprobar(r["cambios"] == 1, "revisión: un cambio en la segunda revisión")
    comprobar(revision.guardar(carpeta, filas, "Otro revisor")["cambios"] == 0, "revisión: sin cambios no escribe")
    hist = revision.historial(carpeta)
    comprobar(len(hist) == 3 and hist[0]["Decisión anterior"] == "Confirmado" and hist[0]["Revisor"] == "Otro revisor",
              "revisión: el historial conserva las decisiones anteriores")
    vig = revision.vigente(carpeta)
    comprobar(vig[hall[0]["N.°"]]["Revisor"] == "Revisora de prueba" and vig[hall[1]["N.°"]]["Revisor"] == "Otro revisor",
              "revisión: las filas sin cambios conservan su revisor")
    rs = revision.resumen(carpeta, len(hall))
    comprobar(rs["Descartado"] == 1 and rs["Reclasificado a O"] == 1 and rs["Pendiente"] == len(hall) - 2,
              "revisión: resumen por decisión")
    at3.run()
    sin_excepciones(at3, "revisión: con historial")
    comprobar(any("Otro revisor" in d.value.to_string() for d in at3.dataframe), "revisión: historial visible")
    from agente import formularios_pims  # noqa: E402
    a4 = formularios_pims.generar(carpeta, revisado=True)
    comprobar(any("Otro revisor" in t for t in a4.values()), "formularios revisados con la nueva revisión")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print(f"OK {ok} · FALLAS {fallas}")
sys.exit(1 if fallas else 0)
