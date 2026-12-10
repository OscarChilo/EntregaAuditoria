"""Agente de evidencias y auditoría del PIMS: orquesta SK-02, SK-03 y SK-04 sobre un conjunto de evidencias.

Uso (desde la raíz del proyecto):
  python -m agente.auditar <plan.json> <carpeta de evidencias> [--etiqueta ...] [--modelo ...] [--seco]

  --seco   arma y guarda todo lo que se enviaría, sin llamar a Gemini.

Guarda en resultados_agente/<etiqueta>_<fecha>_<código>/:
  lista_verificacion.md/.csv, hallazgos.md/.csv, plan_accion.md/.csv, informe_auditoria.md,
  verificacion.md, metadatos.json y llamadas/ (lo enviado y la respuesta original de cada llamada).
  Desde la v0.5, si el código de la auditoría está en la BD-PIMS-UNSA: seguimiento.md/.csv,
  comparacion_versiones.md, programa_auditoria.md y carga_BD-PIMS-UNSA.sql.
La clave de la simulación (simulacion/clave/) nunca se lee aquí.
"""

import argparse
import json
import sys
import time
from datetime import date, datetime
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from agente import evidencias, programa, registros, requisitos, salidas, seguimiento, verificar, versiones  # noqa: E402
from agente.bd import BD, DIR_BD, anonimizar  # noqa: E402
from conexion.config import MODELOS, MODELO_ACTIVO  # noqa: E402

DIR_SKILL = RAIZ / "skill"
ARCH_AGENTE = RAIZ / "agente" / "agente_auditoria_pims.md"
PAUSA = 4  # segundos entre llamadas (límite de 15 solicitudes por minuto)
TPM_MAX = 150_000  # tokens por minuto (estimados como caracteres ÷ 4). El nivel gratuito admite 250 000, pero Google cuenta
#                    más tokens que la estimación: en la ejecución 11 un tope de 200 000 dio error 429


def esperar_cuota(ventana: list[tuple[float, int]], tokens: int, aviso=print, ahora=time.monotonic, dormir=time.sleep) -> None:
    """Espera hasta que los tokens enviados en los últimos 60 s más los de esta llamada quepan en TPM_MAX.
    Con 33 documentos cada llamada de SK-02 lleva ~56 000 tokens: sin esta espera, cinco respuestas rápidas
    seguidas superarían el límite por minuto y la API respondería 429, que no se reintenta."""
    while True:
        t = ahora()
        ventana[:] = [(m, n) for m, n in ventana if t - m < 60]
        usados = sum(n for _, n in ventana)
        if not ventana or usados + tokens <= TPM_MAX:
            ventana.append((t, tokens))
            return
        espera = 60 - (t - ventana[0][0]) + 1
        aviso(f"    Pausa de {espera:.0f} s para no superar {TPM_MAX // 1000} mil tokens por minuto")
        dormir(espera)
AGENTE_VERSION = "0.8.0"  # 0.2: Anexo A completo y 9 lotes · 0.3: segunda pasada y resultado ajustado ·
#                         0.3.1: citas aproximadas toleradas y regla de ausencia total ·
#                         0.4: temperatura 0,2 y SK-03 v0.2 (un hallazgo por resultado N/O/M, respuesta JSON) ·
#                         0.4.1: la temperatura 0,2 solo en SK-03; SK-02 y SK-04 con la del modelo ·
#                         0.5: paso E — BD-PIMS-UNSA: seguimiento de hallazgos anteriores, comparación entre
#                              versiones, programa plurianual, códigos HAL-AAAA-NNN y carga en la BD (C2–C8) ·
#                         0.5.1: segunda pasada también para las filas de seguimiento y su resultado por reglas ·
#                         0.7: pruebas sobre registros de la BD (agente/registros.py): cada lote recibe solo las
#                              pruebas RG de sus requisitos; las exportaciones de registros no son evidencia documental ·
#                         0.7.1: citas débiles (encabezado, título, propósito, historial, acción declarada) → segunda
#                                pasada y como máximo O; seguimiento coherente con el resultado del mismo requisito;
#                                RG-09 estado de aprobación de los documentos ·
#                         0.7.2: filas con «|» dentro de las citas y sin columna de hallazgo: el resultado es la
#                                primera celda válida (en las ejecuciones 14–16 tres filas perdían su resultado)
#                         0.8.0: formularios FOR-PIMS-10-A3, A4 y A5 llenos (borrador; la versión revisada aplica la
#                                revisión del equipo). No cambia el análisis: los resultados son los de la v0.7.2
TAM_REVISION = 15  # filas por llamada en la segunda pasada
TEMPERATURA = 0.2  # v0.4: todas las llamadas · desde la v0.4.1: solo la redacción de SK-03


def _leer(*rutas: Path) -> str:
    return "\n\n".join(f"===== ARCHIVO: {r.relative_to(RAIZ).as_posix()} =====\n{r.read_text(encoding='utf-8')}"
                       for r in rutas)


def instrucciones(skill: str) -> str:
    d = DIR_SKILL / skill
    return "Eres el Agente de Evidencias y Auditoría del PIMS.\n\n" + _leer(
        ARCH_AGENTE, *[d / n for n in ("SKILL.md", "criterios.md", "formato_resultado.md") if (d / n).exists()])


def contexto(plan: dict) -> str:
    return ("<<<CONTEXTO DE LA AUDITORÍA>>>\n"
            f"Organización: {plan['organizacion']}\nAuditoría: {plan['codigo']} — {plan['nombre']}\n"
            f"Objetivo: {plan['objetivo']}\nAlcance: {plan['alcance']}\nCriterios: {plan['criterios']}\n"
            "<<<FIN DEL CONTEXTO>>>")


def _elementos(r: dict) -> str:
    return " · ".join(f"{e['codigo']} {'[recomendación] ' if e['recomendacion'] else ''}{e['texto']}"
                      for e in r["elementos"])


def mensaje_sk02(plan: dict, nombre: str, lote: list[dict], bloque_docs: str) -> list[str]:
    tabla = ["<<<REQUISITOS DEL LOTE>>>", f"Lote: {nombre}", "",
             "| ID | Requisito | Elementos a evaluar | Información documentada exigida |", "|---|---|---|---|"]
    tabla += [f"| {r['id']} | {r['requisito']} | {_elementos(r)} | {r['id_r']} |" for r in lote]
    tabla.append("<<<FIN DE LOS REQUISITOS>>>")
    filas = ["<<<PLANTILLA DE FILAS (cópiala y completa las columnas vacías)>>>",
             "| ID | Requisito | Elementos | Resultado | Evidencia encontrada | Hallazgo propuesto |",
             "|---|---|---|---|---|---|"] + [
        f"| {r['id']} | {r['requisito']} | {' · '.join(e['codigo'] + ' ?' for e in r['elementos'])} |  |  |  |"
        for r in lote]
    filas.append("<<<FIN DE LA PLANTILLA>>>")
    return [contexto(plan), "\n".join(tabla), "\n".join(filas),
            f"Aplica SK-02 al lote «{nombre}» con las evidencias siguientes.\n\n{bloque_docs}"]


def mensaje_revision(plan: dict, observadas: list[tuple[dict, dict]], bloque_docs: str) -> list[str]:
    """observadas: [(requisito, fila de la primera pasada)]."""
    tabla = ["<<<REQUISITOS A REVISAR>>>", "| ID | Requisito | Elementos a evaluar | Información documentada exigida |",
             "|---|---|---|---|"] + [f"| {r['id']} | {r['requisito']} | {_elementos(r)} | {r['id_r']} |" for r, _ in observadas]
    tabla.append("<<<FIN DE LOS REQUISITOS>>>")
    previas = ["<<<RESPUESTA ANTERIOR Y OBSERVACIÓN DEL VERIFICADOR>>>"]
    for r, f in observadas:
        obs = []
        if f.get("no_literales"):
            obs.append(f"las citas de {', '.join(f['no_literales'])} no aparecen literalmente en el documento indicado")
        for k, m in f.get("debiles", {}).items():
            obs.append(f"la cita de {k} es {m}: busca el contenido que demuestra el elemento")
        if not f.get("coherente", True):
            obs.append(f"el resultado «{f['resultado']}» no es coherente con los elementos declarados")
        previas.append(f"- {r['id']}: resultado anterior «{f['resultado']}»; elementos anteriores: {f['elementos_texto']}\n"
                       f"  Observación: {'; '.join(obs) or 'revisar'}.")
    previas.append("<<<FIN>>>")
    filas = ["<<<PLANTILLA DE FILAS (cópiala y completa las columnas vacías)>>>",
             "| ID | Requisito | Elementos | Resultado | Evidencia encontrada | Hallazgo propuesto |", "|---|---|---|---|---|---|"] + [
        f"| {r['id']} | {r['requisito']} | {' · '.join(e['codigo'] + ' ?' for e in r['elementos'])} |  |  |  |"
        for r, _ in observadas] + ["<<<FIN DE LA PLANTILLA>>>"]
    return [contexto(plan), "\n".join(tabla), "\n".join(previas), "\n".join(filas),
            f"Aplica la segunda pasada de SK-02 a estas filas con las evidencias siguientes.\n\n{bloque_docs}"]


def mensaje_sk03(plan: dict, fecha_base: date, nmo: list[dict], bloque_docs: str) -> list[str]:
    t = ["<<<RESULTADOS N, O y M DE SK-02>>>", "| ID | Requisito | Resultado | Elementos | Hallazgo propuesto |",
         "|---|---|---|---|---|"]
    t += [f"| {r['id']} | {r['requisito']} | {r['resultado']} | {r['elementos_texto']} | {r['hallazgo']} |" for r in nmo]
    t.append("<<<FIN DE LOS RESULTADOS>>>")
    return [contexto(plan), f"Fecha base para las fechas compromiso: {fecha_base.isoformat()}", "\n".join(t),
            f"Aplica SK-03. Toma los roles responsables de estos documentos:\n\n{bloque_docs}"]


def mensaje_sk03_v02(plan: dict, base: list[dict], bloque_docs: str) -> list[str]:
    """SK-03 v0.2: el programa ya asignó N.°, clasificación y requisito; el modelo redacta cada hallazgo."""
    t = ["<<<HALLAZGOS A REDACTAR (uno por fila; conserva el N.°)>>>",
         "| N.° | Clasificación | Requisito | Texto del requisito | Elementos según SK-02 (estado y cita) | "
         "Evidencia encontrada (SK-02) | Hallazgo propuesto (SK-02) |", "|---|---|---|---|---|---|---|"]
    t += [f"| {b['id']} | {b['clasificacion']} | {b['requisitos']} | {b['fila']['requisito']} | "
          f"{b['fila']['elementos_texto']} | {b['fila']['evidencia']} | {b['fila']['hallazgo']} |" for b in base]
    t.append("<<<FIN>>>")
    return [contexto(plan), "\n".join(t),
            f"Aplica SK-03 y devuelve el JSON con exactamente {len(base)} hallazgos "
            f"({', '.join(b['id'] for b in base)}). Toma los roles responsables de estos documentos:\n\n{bloque_docs}"]


def mensaje_sk04(plan: dict, resultados: list[dict], hallazgos: list[dict], verifs: list[dict] | None = None) -> list[str]:
    c = salidas.conteos(resultados)
    h = ["| N.° | Clasificación | Requisitos | Descripción |", "|---|---|---|---|"]
    h += [f"| {x.get('codigo') or x['id']} | {x['clasificacion']} | {x['requisitos']}"
          f"{' (reabre ' + x['reabre'] + ')' if x.get('reabre') else ''} | {x['descripcion']} |" for x in hallazgos]
    sin = [r["id"] for r in resultados if r["resultado"] == "Sin evidencia"]
    seg = ([("Seguimiento de hallazgos anteriores (ISO 19011 6.7): "
             + "; ".join(f"{v['codigo']} [{v['etiqueta']}]" for v in verifs))] if verifs else [])
    return [contexto(plan), *seg,
            "Conteos calculados por el programa: " + ", ".join(f"{k}: {v}" for k, v in c.items())
            + f"; requisitos verificados: {len(resultados)}.",
            "Hallazgos:\n" + "\n".join(h),
            "Requisitos sin evidencia: " + (", ".join(sin) or "ninguno"),
            "Aplica SK-04 y redacta el resumen ejecutivo, las conclusiones y las limitaciones. "
            "En esta auditoría solo hubo revisión documental: no hubo entrevistas ni muestreo en campo."]


def _rel(ruta: Path) -> str:
    try:
        return ruta.relative_to(RAIZ).as_posix()
    except ValueError:
        return str(ruta)


def abrir_bd(plan: dict, carpeta_bd: Path = DIR_BD) -> BD | None:
    """La BD-PIMS-UNSA, si existe y registra la auditoría del plan; si no (p. ej., documentos subidos), None."""
    try:
        bd = BD(carpeta_bd)
    except (FileNotFoundError, ValueError):
        return None
    return bd if bd.auditoria(plan["codigo"]) else None


def versiones_vigentes(bd: BD | None, docs: list[dict], fecha: str) -> dict[str, str]:
    """Código -> versión (C6, p. ej., «3.10») de cada documento de evidencia: la registrada en la BD o, si no está,
    la de su encabezado."""
    out = {}
    for d in docs:
        v = bd.version_vigente(d["codigo"], fecha) if bd else None
        if v and Path(v["file"]).name == d["archivo"]:
            out[d["codigo"]] = v["version"]
        else:
            m = requisitos.re.search(r"^\|\s*Versión\s*\|\s*([\d.]+)\s*\|", d["texto"], requisitos.re.M)
            if m:
                a, _, b = m.group(1).partition(".")
                out[d["codigo"]] = f"{a}.{(b or '0').ljust(2, '0')}"
    return out


def codigos_hal(plan: dict, hallazgos: list[dict]) -> None:
    """C4: HAL-AAAA-NNN (interna) o HAL-AAAA-ENN (externa), en orden N, O, M. Se asigna una sola vez."""
    anio = plan["codigo"][4:8]
    hallazgos.sort(key=lambda h: verificar.ORDEN[h["clasificacion"]])
    for n, h in enumerate(hallazgos, start=1):
        h["codigo"] = f"HAL-{anio}-E{n:02d}" if plan.get("tipo") == "E" else f"HAL-{anio}-{n:03d}"


def auditar(plan: dict, carpeta_evidencias, etiqueta: str = "", modelo: str | None = None, seco: bool = False,
            reprocesar=None, aviso=print, reanudar=None) -> dict:
    """Ejecuta la auditoría completa. Devuelve {"ok", "mensaje", "carpeta"}; la usan el comando y la interfaz."""
    a = SimpleNamespace(etiqueta=etiqueta, modelo=modelo, seco=seco, reprocesar=reprocesar, reanudar=reanudar)
    docs = evidencias.cargar(Path(carpeta_evidencias))
    textos = {d["codigo"]: verificar.norm(d["texto"]) for d in docs}
    bloque_docs = evidencias.bloque(docs)
    meta_previa = None
    if a.reprocesar:
        meta_previa = json.loads((Path(a.reprocesar) / "metadatos.json").read_text(encoding="utf-8"))
    # Las ejecuciones anteriores a la v0.2 del agente se reprocesan con su alcance y lotes originales
    # (Anexo A parcial, A.3 solo con título), para no cambiar retrospectivamente sus resultados.
    legado = meta_previa is not None and "agente_version" not in meta_previa
    anexo_a = (meta_previa or {}).get("plan", plan).get("anexo_a", "completo") if legado else plan.get("anexo_a", "completo")
    reqs = requisitos.alcance([d["texto"] for d in docs], anexo_a, con_a2a3=not legado)
    lotes = requisitos.lotes(reqs, requisitos.GRUPOS_V01 if legado else None)
    modelo = MODELOS.get(a.modelo, a.modelo) if a.modelo else MODELO_ACTIVO
    fecha_base = date.fromisoformat(plan["fin"])

    previas = {}
    if a.reprocesar:
        carpeta = Path(a.reprocesar).resolve()
        meta = meta_previa
        previas = {l["n"]: l for l in meta["llamadas"]}
        meta["reprocesado"] = datetime.now().isoformat(timespec="seconds")
    else:
        prefijo = f"{a.etiqueta}_" if a.etiqueta else ""
        carpeta = (Path(a.reanudar).resolve() if a.reanudar else
                   RAIZ / "resultados_agente" / f"{prefijo}{datetime.now():%Y%m%d-%H%M%S}_{plan['codigo']}")
        (carpeta / "llamadas").mkdir(parents=True, exist_ok=bool(a.reanudar))
        meta = {"plan": plan, "modelo": modelo, "documentos": [{k: d[k] for k in ("codigo", "titulo", "archivo")} for d in docs],
                "requisitos": len(reqs), "lotes": [[n, [r["id"] for r in g]] for n, g in lotes], "llamadas": [],
                "seco": a.seco, "fecha": datetime.now().isoformat(timespec="seconds"),
                "agente_version": AGENTE_VERSION, "anexo_a": anexo_a,
                "versiones": {s: requisitos.re.search(r"^version:\s*(\S+)", (DIR_SKILL / s / "SKILL.md").read_text(
                    encoding="utf-8"), requisitos.re.M).group(1) for s in ("sk02", "sk03", "sk04")}}
    n_llamada = 0
    ventana_tokens: list[tuple[float, int]] = []  # (momento, tokens) de las llamadas del último minuto
    version = lambda s: tuple(int(x) for x in str(s).split(".") if x.isdigit())  # noqa: E731
    v031 = version(meta.get("agente_version", "0")) >= version("0.3.1")  # tolerancia y regla de ausencia
    v04 = version(meta.get("agente_version", "0")) >= version("0.4")  # temperatura y SK-03 en JSON
    v041 = version(meta.get("agente_version", "0")) >= version("0.4.1")  # temperatura baja solo en SK-03
    v05 = version(meta.get("agente_version", "0")) >= version("0.5")  # paso E: BD-PIMS-UNSA
    v051 = version(meta.get("agente_version", "0")) >= version("0.5.1")  # segunda pasada del seguimiento
    v07 = version(meta.get("agente_version", "0")) >= version("0.7")  # pruebas sobre registros
    v071 = version(meta.get("agente_version", "0")) >= version("0.7.1")  # citas débiles y coherencia del seguimiento
    v072 = version(meta.get("agente_version", "0")) >= version("0.7.2")  # reconstrucción de filas con «|»
    bd = abrir_bd(plan) if v05 else None
    comparaciones, pendientes, bloque_sk02 = [], [], bloque_docs
    if bd:
        comparaciones = versiones.comparar(bd, docs, plan["fin"])
        if comparaciones:
            bloque_sk02 = bloque_docs + "\n\n" + versiones.bloque(comparaciones)
        pendientes = seguimiento.preparar(bd, plan)
        (carpeta / "comparacion_versiones.md").write_text(versiones.informe(comparaciones, plan), encoding="utf-8")
        (carpeta / "programa_auditoria.md").write_text(programa.generar(bd, plan["inicio"]), encoding="utf-8")
        meta["bd"] = {"archivos": [x.name for x in bd.archivos], "por_verificar": [h["codigo"] for h in pendientes],
                      "reglas": {h["codigo"]: h["regla"] for h in pendientes if h["regla"]},
                      "documentos_comparados": len(comparaciones)}
    pruebas = registros.preparar(bd, plan, docs, con_rg09=v071) if v07 else []
    if pruebas:
        textos |= {p["codigo"]: verificar.norm(p["texto"]) for p in pruebas}
        salidas.pruebas_registros(carpeta, plan, pruebas)
        meta["registros"] = {"corte": registros.corte_de(plan),
                             "pruebas": {p["codigo"]: {"requisitos": p["requisitos"], "excepciones": p["excepciones"]}
                                         for p in pruebas}}
    est = verificar.estructura({x["codigo"]: x["texto"] for x in docs + pruebas}) if v071 else None
    if v071:
        textos = {x["codigo"]: verificar.texto_para_citas(x["texto"]) for x in docs + pruebas}

    def con_registros(bloque: str, ids) -> str:
        """El bloque de evidencias más las pruebas sobre registros de esos requisitos (v0.7)."""
        b = registros.bloque(registros.para(pruebas, ids))
        return bloque + "\n\n" + b if b else bloque
    if v04 and not a.reprocesar:
        meta["temperatura"] = {"SK-03": TEMPERATURA, "SK-02 y SK-04": "la del modelo"} if v041 else TEMPERATURA

    def llamar(skill: str, nombre: str, partes: list[str], extra: Path | list[Path] | None = None,
               esquema: dict | None = None) -> dict | None:
        nonlocal n_llamada
        n_llamada += 1
        base = f"{n_llamada:02d}_{skill.lower().replace('-', '')}_{requisitos.re.sub(r'[^a-z0-9]+', '-', nombre.lower()).strip('-')}"
        if a.reprocesar:
            guardada = carpeta / "llamadas" / f"{base}_respuesta.md"
            if not guardada.exists():
                return {"error": f"no hay respuesta guardada {guardada.name}"}
            return {"texto": guardada.read_text(encoding="utf-8"),
                    "finish_reason": previas.get(n_llamada, {}).get("finish_reason")}
        guardada = carpeta / "llamadas" / f"{base}_respuesta.md"
        if a.reanudar and guardada.exists():  # ejecución interrumpida: se reutiliza la respuesta ya recibida
            texto = guardada.read_text(encoding="utf-8")
            fin = (carpeta / "llamadas" / f"{base}_fin.txt")
            finish = fin.read_text(encoding="utf-8").strip() if fin.exists() else (
                "STOP" if any(c in texto for c in verificar.CIERRE.values()) else None)
            meta["llamadas"].append({"n": n_llamada, "skill": skill, "lote": nombre, "reutilizada": True,
                                     "finish_reason": finish, "finish_reason_inferido": not fin.exists()})
            aviso(f"[{n_llamada}] {skill} · {nombre} · respuesta reutilizada")
            return {"texto": texto, "finish_reason": finish}
        extras = extra if isinstance(extra, list) else [extra] if extra else []
        instr = instrucciones(skill.lower().replace("-", "")) + "".join(
            f"\n\n===== ARCHIVO: {x.relative_to(RAIZ).as_posix()} =====\n{x.read_text(encoding='utf-8')}" for x in extras)
        (carpeta / "llamadas" / f"{base}_enviado.md").write_text(
            f"# Instrucciones\n\n{instr}\n\n# Mensaje\n\n" + "\n\n".join(partes), encoding="utf-8")
        tam = len(instr) + sum(len(p) for p in partes)
        aviso(f"[{n_llamada}] {skill} · {nombre} · ~{tam // 4} tokens de entrada (estimado)")
        if a.seco:
            meta["llamadas"].append({"n": n_llamada, "skill": skill, "lote": nombre, "caracteres": tam})
            return None
        from conexion.gemini import generar
        if n_llamada > 1:  # el modelo «final» admite 5 solicitudes por minuto (conexion/config.py)
            time.sleep(13 if modelo == MODELOS["final"] else PAUSA)
        esperar_cuota(ventana_tokens, tam // 4, aviso)
        try:
            temp = TEMPERATURA if v04 and (not v041 or skill == "SK-03") else None
            r = (generar(instr, partes, modelo, temperatura=temp, esquema_json=esquema) if v04
                 else generar(instr, partes, modelo))
        except Exception as e:  # p. ej., corte de internet: se registra y la ejecución puede reanudarse
            r = {"error": f"{type(e).__name__}: {e}", "modelo": modelo}
        meta["llamadas"].append({"n": n_llamada, "skill": skill, "lote": nombre,
                                 **{k: r.get(k) for k in ("finish_reason", "uso", "intentos_fallidos", "error")}})
        if "error" in r:
            aviso(f"    Error de la API: {r['error']}")
            aviso(f"    Para continuar sin repetir llamadas: --reanudar {carpeta}")
            return r
        guardada.write_text(r["texto"], encoding="utf-8")
        (carpeta / "llamadas" / f"{base}_fin.txt").write_text(str(r.get("finish_reason")), encoding="utf-8")
        return r

    def guardar_meta():
        (carpeta / "metadatos.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    # 1. SK-02 por lote
    resultados, observaciones, citas = [], [], []
    for nombre, lote in lotes:
        r = llamar("SK-02", nombre, mensaje_sk02(plan, nombre, lote, con_registros(bloque_sk02, [q["id"] for q in lote])))
        if r is None:
            continue
        if "error" in r:
            guardar_meta()
            return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
        v = verificar.sk02(r["texto"], r["finish_reason"], lote, textos, f"SK-02 · {nombre}", tolerancia=v031, est=est, reconstruir=v072)
        resultados += v["resultados"]
        observaciones += v["observaciones"]
        citas += v["citas"]
    # 1 bis. Seguimiento de hallazgos anteriores con acciones cerradas (v0.5; las demás los decide el programa)
    filas_seg = []
    reqs_seg = seguimiento.requisitos(pendientes)
    if reqs_seg:
        ids_seg = [h["requisito"] for h in pendientes if not h["regla"]]
        r = llamar("SK-02", "seguimiento", mensaje_sk02(plan, seguimiento.PROCESO, reqs_seg, con_registros(bloque_sk02, ids_seg)),
                   extra=DIR_SKILL / "sk02" / "seguimiento.md")
        if r is not None:
            if "error" in r:
                guardar_meta()
                return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
            v = verificar.sk02(r["texto"], r["finish_reason"], reqs_seg, textos, "SK-02 · seguimiento", tolerancia=True, est=est, reconstruir=v072)
            observaciones += v["observaciones"]
            citas += [dict(c, paso="seguimiento") for c in v["citas"]]
            filas_seg = v["resultados"]
    if a.seco:
        if v04:
            llamar("SK-03", "hallazgos", mensaje_sk03_v02(plan, [], bloque_docs), esquema=verificar.ESQUEMA_SK03)
        else:
            llamar("SK-03", "hallazgos", mensaje_sk03(plan, fecha_base, [], bloque_docs))
        llamar("SK-04", "conclusiones", mensaje_sk04(plan, [], [], seguimiento.consolidar(pendientes, [])))
        guardar_meta()
        return {"ok": True, "mensaje": f"Ensayo en seco: {n_llamada} llamadas preparadas en {_rel(carpeta)}", "carpeta": carpeta}
    # 1 bis. Segunda pasada (autocorrección) y resultado ajustado: desde la v0.3 del agente.
    # Las ejecuciones anteriores se reprocesan sin estos pasos, para no cambiar sus resultados.
    mejoras = version(meta.get("agente_version", "0")) >= version("0.3")
    if mejoras:
        por_id = {r["id"]: r for r in reqs}
        observadas = [(por_id[f["id"]], f) for f in resultados if f["alertas"]]
        segunda = {}
        for k in range(0, len(observadas), TAM_REVISION):
            grupo = observadas[k:k + TAM_REVISION]
            r = llamar("SK-02", f"revision {k // TAM_REVISION + 1}",
                       mensaje_revision(plan, grupo, con_registros(bloque_sk02, [q["id"] for q, _ in grupo])),
                       extra=DIR_SKILL / "sk02" / "revision.md")
            if "error" in r:
                guardar_meta()
                return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
            v = verificar.sk02(r["texto"], r["finish_reason"], [q for q, _ in grupo], textos,
                               f"SK-02 · segunda pasada {k // TAM_REVISION + 1}", tolerancia=v031, est=est, reconstruir=v072)
            segunda |= {f["id"]: f for f in v["resultados"]}
            observaciones += v["observaciones"]
            citas += [dict(c, paso="segunda pasada") for c in v["citas"]]
        finales = []
        for f in resultados:
            base, origen = f, "1.ª pasada"
            if f["alertas"]:
                if f["id"] in segunda:
                    base, origen = segunda[f["id"]], "2.ª pasada"
                else:
                    origen = "1.ª pasada (sin respuesta en la 2.ª)"
            res, motivo = (verificar.resultado_v071(base) if v071 else verificar.resultado_final(base) if v031
                           else verificar.resultado_ajustado(base))
            nueva = dict(base, resultado=res, resultado_modelo=f["resultado"],
                         origen=origen + (f" + {motivo}" if motivo else ""))
            if motivo and nueva["hallazgo"].strip() in ("", "—", "-"):
                nueva["hallazgo"] = f"{f['requisito']}: elementos sin evidencia verificable ({', '.join(base['no_literales'])})."
            finales.append(nueva)
        resultados = finales
        meta["segunda_pasada"] = {"filas_revisadas": len(observadas),
                                  "cambiaron": sum(1 for f in resultados if f["resultado"] != f["resultado_modelo"])}
    # 1 ter. Filas de seguimiento: segunda pasada (v0.5.1) y resultado final
    if filas_seg and v051:
        por_seg = {r["id"]: r for r in reqs_seg}
        obs_seg = [(por_seg[f["id"]], f) for f in filas_seg if f["alertas"] or f.get("no_literales") or f.get("debiles")]
        if obs_seg:
            r = llamar("SK-02", "revision seguimiento",
                       mensaje_revision(plan, obs_seg, con_registros(bloque_sk02, [h["requisito"] for h in pendientes])),
                       extra=[DIR_SKILL / "sk02" / "revision.md", DIR_SKILL / "sk02" / "seguimiento.md"])
            if "error" in r:
                guardar_meta()
                return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
            v = verificar.sk02(r["texto"], r["finish_reason"], [q for q, _ in obs_seg], textos,
                               "SK-02 · segunda pasada del seguimiento", tolerancia=True, est=est, reconstruir=v072)
            observaciones += v["observaciones"]
            citas += [dict(c, paso="segunda pasada del seguimiento") for c in v["citas"]]
            nuevas = {f["id"]: f for f in v["resultados"]}
            filas_seg = [nuevas.get(f["id"], f) for f in filas_seg]
    finales_seg = []
    for f in filas_seg:
        res, motivo = (verificar.resultado_v071(f, seguimiento=True) if v071 else verificar.resultado_seguimiento(f) if v051
                       else verificar.resultado_ajustado(f))
        finales_seg.append(dict(f, resultado=res, resultado_modelo=f["resultado"], origen=motivo or "1.ª pasada"))
    filas_seg = finales_seg
    salidas.lista_verificacion(carpeta, plan, resultados)

    # 2. SK-03 con los resultados N, O y M
    nmo = [x for x in resultados if x["resultado"] in ("N", "O", "M")]
    hallazgos, planes = [], {}
    verifs = seguimiento.consolidar(pendientes, filas_seg) if bd else []
    if v071:  # ISO 19011 6.7: no es eficaz si el mismo requisito vuelve a salir N u O en esta auditoría
        seguimiento.coherencia(verifs, resultados)
    reabrir = [x for x in verifs if x["etiqueta"] == "NO EFICAZ"]
    if (nmo or reabrir) and v04:
        base = verificar.armar_hallazgos(nmo)
        for x in reabrir:  # C5: un seguimiento no eficaz reabre el hallazgo; si SK-02 ya tiene el mismo requisito, se une
            b = next((b for b in base if b["fila"]["id"] == x["requisito"] and not b.get("reabre")), None)
            if b:
                b["reabre"] = x["codigo"]
            else:
                b = {"id": f"H-{len(base) + 1:02d}", "clasificacion": x["clasificacion_reapertura"],
                     "requisitos": f"{x['requisito']} (seguimiento de {x['codigo']})",
                     "fila": dict(x["fila"], id=x["codigo"]), "reabre": x["codigo"], "edicion": x["edicion"],
                     "requisito_id": x["requisito"]}
                base.append(b)
            x["reabierto_como"] = b["id"]
        pedir, intento = base, 0
        while pedir and intento < 2:  # una llamada y, si faltan hallazgos, una más solo con los que faltan
            intento += 1
            r = llamar("SK-03", "hallazgos" if intento == 1 else "hallazgos faltantes",
                       mensaje_sk03_v02(plan, pedir, con_registros(bloque_docs, [b.get("requisito_id") or b["fila"]["id"] for b in pedir])),
                       esquema=verificar.ESQUEMA_SK03)
            if "error" in r:
                if a.reprocesar and intento > 1:  # la ejecución original no necesitó la segunda llamada
                    n_llamada -= 1  # no existió: la numeración de las llamadas siguientes no cambia
                    observaciones.append({"paso": "SK-03", "regla": "reproceso",
                                          "detalle": f"{len(pedir)} hallazgos sin redacción: la ejecución original "
                                                     "no tenía esas filas (se recuperaron al reprocesar)"})
                    break
                guardar_meta()
                return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
            v = verificar.sk03_json(r["texto"], r["finish_reason"], pedir, textos, fecha_base, f"SK-03 · intento {intento}")
            hallazgos += v["hallazgos"]
            planes |= v["planes"]
            observaciones += v["observaciones"]
            pedir = [b for b in pedir if b["id"] in v["faltan"]]
        orden = [b["id"] for b in base]
        hallazgos.sort(key=lambda h: orden.index(h["id"]))
        if v05:  # C4: requisito de origen, edición, etiqueta del ítem y código HAL estable
            info = {b["id"]: b for b in base}
            for h in hallazgos:
                b = info[h["id"]]
                h["reabre"] = b.get("reabre")
                h["requisito_id"] = b.get("requisito_id") or b["fila"]["id"]
                h["edicion"] = b.get("edicion") or "ISO/IEC 27701:2025"
                h["etiqueta_item"] = "NO EFICAZ" if b.get("edicion") else salidas.ETIQUETA_C3.get(b["fila"]["resultado"], "NO CUMPLE")
            codigos_hal(plan, hallazgos)
            cod = {h["id"]: h["codigo"] for h in hallazgos}
            for x in verifs:
                if x.get("reabierto_como"):
                    x["reabierto_como"] = cod.get(x["reabierto_como"], x["reabierto_como"])
            orden = [h["id"] for h in hallazgos]
            if bd:  # C8: en los textos libres solo cargos y unidades
                personas = bd.personas()
                for h in hallazgos:
                    h["descripcion"], h["evidencia"] = anonimizar(h["descripcion"], personas), anonimizar(h["evidencia"], personas)
                for pl in planes.values():
                    for k in ("correccion", "accion", "responsable", "eficacia"):
                        pl[k] = anonimizar(pl[k], personas)
        planes = {i: planes[i] for i in orden if i in planes}
        for b in pedir:
            observaciones.append({"paso": "SK-03", "regla": "cobertura",
                                  "detalle": f"{b['id']} ({b['requisitos']}): sin redacción tras dos intentos"})
        meta["sk03"] = {"esperados": len(base), "redactados": len(hallazgos), "llamadas": intento}
    elif nmo:
        r = llamar("SK-03", "hallazgos", mensaje_sk03(plan, fecha_base, nmo, bloque_docs))
        if "error" in r:
            guardar_meta()
            return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
        v = verificar.sk03(r["texto"], r["finish_reason"], nmo, textos, fecha_base, "SK-03")
        hallazgos, planes = v["hallazgos"], v["planes"]
        observaciones += v["observaciones"]
    salidas.hallazgos_y_planes(carpeta, plan, hallazgos, planes)
    if bd:
        personas = bd.personas()
        for x in verifs:  # C8
            x["evidencia"] = anonimizar(x["evidencia"], personas)
        salidas.seguimiento(carpeta, plan, verifs)

    # 3. SK-04: conclusiones
    r = llamar("SK-04", "conclusiones", mensaje_sk04(plan, resultados, hallazgos, verifs))
    if "error" in r:
        guardar_meta()
        return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
    v = verificar.sk04(r["texto"], r["finish_reason"],
                       {h["id"] for h in hallazgos} | {h.get("codigo", "") for h in hallazgos} | {x["codigo"] for x in verifs}
                       | {h["codigo"] for h in (bd.hallazgos() if bd else [])}, "SK-04")
    observaciones += v["observaciones"]

    if bd:
        ia = {"modelo": modelo, "agente": meta.get("agente_version"), "documentos": len(docs), "llamadas": n_llamada,
              "registros": len(pruebas),
              "skills": ", ".join(f"SK-{k[2:]} v{x}" for k, x in meta.get("versiones", {}).items()),
              "temperatura": ("; ".join(f"{k}: {x}" for k, x in meta["temperatura"].items())
                              if isinstance(meta.get("temperatura"), dict) else str(meta.get("temperatura", "la del modelo")))}
        salidas.informe(carpeta, plan, resultados, hallazgos, planes, v["texto"], len(observaciones),
                        verifs=verifs, comparaciones=comparaciones, ia=ia, pruebas=pruebas)
        personas = bd.personas()
        salidas.carga_bd(carpeta, plan, resultados, verifs, hallazgos, planes, versiones_vigentes(bd, docs, plan["fin"]),
                         limpiar=lambda t: anonimizar(t, personas))
        meta["seguimiento"] = {x["codigo"]: x["etiqueta"] for x in verifs}
        meta["hallazgos_reabren"] = {h["codigo"]: h["reabre"] for h in hallazgos if h.get("reabre")}
    else:
        salidas.informe(carpeta, plan, resultados, hallazgos, planes, v["texto"], len(observaciones))
    salidas.verificacion(carpeta, observaciones, citas)
    meta["conteos"] = salidas.conteos(resultados)
    meta["hallazgos"] = {k: sum(1 for h in hallazgos if h["clasificacion"] == k) for k in "NOM"}
    meta["observaciones"] = len(observaciones)
    guardar_meta()
    try:  # agente v0.8: borradores de FOR-PIMS-10-A3, A4 y A5 (sin IA; la versión revisada se genera en la app)
        from agente import formularios_pims
        formularios_pims.escribir(carpeta, carpeta / "formularios_pims")
    except Exception as ex:  # los formularios no deben impedir entregar la auditoría
        aviso(f"No se pudieron generar los formularios FOR-PIMS: {ex}")
    return {"ok": True, "carpeta": carpeta,
            "mensaje": f"Listo: {len(resultados)} requisitos · {meta['conteos']} · hallazgos {meta['hallazgos']} · "
                       f"{len(observaciones)} observaciones — {_rel(carpeta)}"}

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("evidencias")
    ap.add_argument("--etiqueta", default="")
    ap.add_argument("--modelo", default=None, help="desarrollo, final o un identificador")
    ap.add_argument("--seco", action="store_true", help="no llama a Gemini")
    ap.add_argument("--reanudar", default=None,
                    help="carpeta de una ejecución interrumpida: reutiliza sus respuestas y llama solo por las que faltan")
    ap.add_argument("--reprocesar", default=None,
                    help="carpeta de una ejecución: vuelve a verificar y armar las salidas con sus respuestas "
                         "guardadas, sin llamar a Gemini (las respuestas originales no se modifican)")
    a = ap.parse_args()
    r = auditar(json.loads(Path(a.plan).read_text(encoding="utf-8")), a.evidencias, a.etiqueta, a.modelo,
                a.seco, a.reprocesar, reanudar=a.reanudar)
    print(r["mensaje"])
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
