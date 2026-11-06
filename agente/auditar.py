"""Agente de evidencias y auditoría del PIMS: orquesta SK-02, SK-03 y SK-04 sobre un conjunto de evidencias.

Uso (desde la raíz del proyecto):
  python -m agente.auditar <plan.json> <carpeta de evidencias> [--etiqueta ...] [--modelo ...] [--seco]

  --seco   arma y guarda todo lo que se enviaría, sin llamar a Gemini.

Guarda en resultados_agente/<etiqueta>_<fecha>_<código>/:
  lista_verificacion.md/.csv, hallazgos.md/.csv, plan_accion.md/.csv, informe_auditoria.md,
  verificacion.md, metadatos.json y llamadas/ (lo enviado y la respuesta original de cada llamada).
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

from agente import evidencias, requisitos, salidas, verificar  # noqa: E402
from conexion.config import MODELOS, MODELO_ACTIVO  # noqa: E402

DIR_SKILL = RAIZ / "skill"
ARCH_AGENTE = RAIZ / "agente" / "agente_auditoria_pims.md"
PAUSA = 4  # segundos entre llamadas (límite de 15 solicitudes por minuto)
AGENTE_VERSION = "0.4.1"  # 0.2: Anexo A completo y 9 lotes · 0.3: segunda pasada y resultado ajustado ·
#                         0.3.1: citas aproximadas toleradas y regla de ausencia total ·
#                         0.4: temperatura 0,2 y SK-03 v0.2 (un hallazgo por resultado N/O/M, respuesta JSON) ·
#                         0.4.1: la temperatura 0,2 solo en SK-03; SK-02 y SK-04 con la del modelo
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


def mensaje_sk04(plan: dict, resultados: list[dict], hallazgos: list[dict]) -> list[str]:
    c = salidas.conteos(resultados)
    h = ["| N.° | Clasificación | Requisitos | Descripción |", "|---|---|---|---|"]
    h += [f"| {x['id']} | {x['clasificacion']} | {x['requisitos']} | {x['descripcion']} |" for x in hallazgos]
    sin = [r["id"] for r in resultados if r["resultado"] == "Sin evidencia"]
    return [contexto(plan),
            "Conteos calculados por el programa: " + ", ".join(f"{k}: {v}" for k, v in c.items())
            + f"; requisitos verificados: {len(resultados)}.",
            "Hallazgos:\n" + "\n".join(h),
            "Requisitos sin evidencia: " + (", ".join(sin) or "ninguno"),
            "Aplica SK-04 y redacta el resumen ejecutivo, las conclusiones y las limitaciones. "
            "En esta auditoría solo hubo revisión documental: no hubo entrevistas ni muestreo en campo."]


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
    version = lambda s: tuple(int(x) for x in str(s).split(".") if x.isdigit())  # noqa: E731
    v031 = version(meta.get("agente_version", "0")) >= version("0.3.1")  # tolerancia y regla de ausencia
    v04 = version(meta.get("agente_version", "0")) >= version("0.4")  # temperatura y SK-03 en JSON
    v041 = version(meta.get("agente_version", "0")) >= version("0.4.1")  # temperatura baja solo en SK-03
    if v04 and not a.reprocesar:
        meta["temperatura"] = {"SK-03": TEMPERATURA, "SK-02 y SK-04": "la del modelo"} if v041 else TEMPERATURA

    def llamar(skill: str, nombre: str, partes: list[str], extra: Path | None = None,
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
        instr = instrucciones(skill.lower().replace("-", "")) + (
            f"\n\n===== ARCHIVO: {extra.relative_to(RAIZ).as_posix()} =====\n{extra.read_text(encoding='utf-8')}"
            if extra else "")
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
        r = llamar("SK-02", nombre, mensaje_sk02(plan, nombre, lote, bloque_docs))
        if r is None:
            continue
        if "error" in r:
            guardar_meta()
            return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
        v = verificar.sk02(r["texto"], r["finish_reason"], lote, textos, f"SK-02 · {nombre}", tolerancia=v031)
        resultados += v["resultados"]
        observaciones += v["observaciones"]
        citas += v["citas"]
    if a.seco:
        if v04:
            llamar("SK-03", "hallazgos", mensaje_sk03_v02(plan, [], bloque_docs), esquema=verificar.ESQUEMA_SK03)
        else:
            llamar("SK-03", "hallazgos", mensaje_sk03(plan, fecha_base, [], bloque_docs))
        llamar("SK-04", "conclusiones", mensaje_sk04(plan, [], []))
        guardar_meta()
        return {"ok": True, "mensaje": f"Ensayo en seco: {n_llamada} llamadas preparadas en {carpeta.relative_to(RAIZ)}", "carpeta": carpeta}
    # 1 bis. Segunda pasada (autocorrección) y resultado ajustado: desde la v0.3 del agente.
    # Las ejecuciones anteriores se reprocesan sin estos pasos, para no cambiar sus resultados.
    mejoras = version(meta.get("agente_version", "0")) >= version("0.3")
    if mejoras:
        por_id = {r["id"]: r for r in reqs}
        observadas = [(por_id[f["id"]], f) for f in resultados if f["alertas"]]
        segunda = {}
        for k in range(0, len(observadas), TAM_REVISION):
            grupo = observadas[k:k + TAM_REVISION]
            r = llamar("SK-02", f"revision {k // TAM_REVISION + 1}", mensaje_revision(plan, grupo, bloque_docs),
                       extra=DIR_SKILL / "sk02" / "revision.md")
            if "error" in r:
                guardar_meta()
                return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
            v = verificar.sk02(r["texto"], r["finish_reason"], [q for q, _ in grupo], textos,
                               f"SK-02 · segunda pasada {k // TAM_REVISION + 1}", tolerancia=v031)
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
            res, motivo = verificar.resultado_final(base) if v031 else verificar.resultado_ajustado(base)
            nueva = dict(base, resultado=res, resultado_modelo=f["resultado"],
                         origen=origen + (f" + {motivo}" if motivo else ""))
            if motivo and nueva["hallazgo"].strip() in ("", "—", "-"):
                nueva["hallazgo"] = f"{f['requisito']}: elementos sin evidencia verificable ({', '.join(base['no_literales'])})."
            finales.append(nueva)
        resultados = finales
        meta["segunda_pasada"] = {"filas_revisadas": len(observadas),
                                  "cambiaron": sum(1 for f in resultados if f["resultado"] != f["resultado_modelo"])}
    salidas.lista_verificacion(carpeta, plan, resultados)

    # 2. SK-03 con los resultados N, O y M
    nmo = [x for x in resultados if x["resultado"] in ("N", "O", "M")]
    hallazgos, planes = [], {}
    if nmo and v04:
        base = verificar.armar_hallazgos(nmo)
        pedir, intento = base, 0
        while pedir and intento < 2:  # una llamada y, si faltan hallazgos, una más solo con los que faltan
            intento += 1
            r = llamar("SK-03", "hallazgos" if intento == 1 else "hallazgos faltantes",
                       mensaje_sk03_v02(plan, pedir, bloque_docs), esquema=verificar.ESQUEMA_SK03)
            if "error" in r:
                if a.reprocesar and intento > 1:  # la ejecución original no necesitó la segunda llamada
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

    # 3. SK-04: conclusiones
    r = llamar("SK-04", "conclusiones", mensaje_sk04(plan, resultados, hallazgos))
    if "error" in r:
        guardar_meta()
        return {"ok": False, "mensaje": f"Error: {r['error']}", "carpeta": carpeta}
    v = verificar.sk04(r["texto"], r["finish_reason"], {h["id"] for h in hallazgos}, "SK-04")
    observaciones += v["observaciones"]

    salidas.informe(carpeta, plan, resultados, hallazgos, planes, v["texto"], len(observaciones))
    salidas.verificacion(carpeta, observaciones, citas)
    meta["conteos"] = salidas.conteos(resultados)
    meta["hallazgos"] = {k: sum(1 for h in hallazgos if h["clasificacion"] == k) for k in "NOM"}
    meta["observaciones"] = len(observaciones)
    guardar_meta()
    return {"ok": True, "carpeta": carpeta,
            "mensaje": f"Listo: {len(resultados)} requisitos · {meta['conteos']} · hallazgos {meta['hallazgos']} · "
                       f"{len(observaciones)} observaciones — {carpeta.relative_to(RAIZ)}"}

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
