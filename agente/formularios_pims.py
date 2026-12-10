"""Formularios del PIMS llenos con los resultados de una ejecución del agente (FOR-PIMS-10 §6.2, 6.8 y 6.10).

  FOR-PIMS-10-A3  Lista de verificación          (Partes 1–3)
  FOR-PIMS-10-A4  Informe de auditoría            (19011 6.5.1 a–k)
  FOR-PIMS-10-A5  Seguimiento de hallazgos        (19011 6.7)

Se arman sin IA con los archivos de la carpeta de la ejecución (no se modifica nada de ella):
  - borrador: las propuestas del agente, con los campos del equipo auditor y de la firma en blanco;
  - revisado: aplica revision_equipo.csv (confirmado / reclasificado / descartado / pendiente) de la app.
El agente no firma: la aprobación es del auditor líder (FOR-PIMS-10 §9).

Uso:  python -m agente.formularios_pims resultados_agente/<ejecución> [--revisado] [--salida carpeta]
"""

import argparse
import csv
import glob
import json
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PLANTILLA_A3 = RAIZ / "formularios" / "FOR-PIMS-10-A3_Lista_de_verificacion.md"
SIGLA = {"Conforme": "C", "N": "N", "O": "O", "M": "M", "Sin evidencia": "SE"}
RE_REQ = re.compile(r"\b(?:A\.\d+(?:\.\d+)+|\d{1,2}(?:\.\d+)+)\b")
DECISIONES = ("Confirmado", "Reclasificado a N", "Reclasificado a O", "Reclasificado a M", "Descartado")


def _leer_csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _celda(x) -> str:
    return " ".join(str("" if x is None else x).split()).replace("|", "/")


def _tabla(cab: list[str], filas: list[list]) -> str:
    l = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    return "\n".join(l + ["| " + " | ".join(_celda(c) for c in f) + " |" for f in filas])


def _corto(t: str, n: int = 220) -> str:
    t = " ".join((t or "").split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def _grupo(req: str) -> str:
    return req[:3] if req.startswith("A.") else req.split(".")[0]


def _preguntas_a3() -> dict[str, tuple[str, str]]:
    """ID → (pregunta, evidencia esperada) de la Parte 1 de la plantilla A3."""
    out = {}
    if PLANTILLA_A3.exists():
        for l in PLANTILLA_A3.read_text(encoding="utf-8").splitlines():
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 3 and re.fullmatch(r"\d{1,2}(?:\.\d+)+", c[0]):
                out[c[0]] = (c[1], c[2])
    return out


def _aplicabilidad(carpeta: Path, meta: dict) -> dict[str, str]:
    """Controles y su «¿Aplica?» según la declaración de aplicabilidad entregada como evidencia (si la hay)."""
    doc = next((d for d in meta.get("documentos", []) if "aplicabilidad" in d.get("titulo", "").lower()), None)
    if not doc:
        return {}
    for base in (carpeta / "evidencias", RAIZ / "simulacion" / "documentos"):
        ruta = base / doc["archivo"]
        if ruta.exists():
            out = {}
            for l in ruta.read_text(encoding="utf-8").splitlines():
                c = [x.strip() for x in l.strip().strip("|").split("|")]
                m = re.match(r"(A\.\d\.x|A\.\d(?:\.\d+)*)\b", c[0]) if len(c) >= 2 else None
                if m and c[1] in ("Sí", "No"):
                    out[m.group(1)] = f"{c[1]} ({doc['codigo']})"
            return out
    return {}


class Ejecucion:
    """Lee la carpeta de una ejecución y, si se pide, aplica la revisión del equipo."""

    def __init__(self, carpeta: Path, revisado: bool = False):
        self.carpeta = carpeta
        self.meta = json.loads((carpeta / "metadatos.json").read_text(encoding="utf-8"))
        self.plan = self.meta["plan"]
        self.lista = _leer_csv(carpeta / "lista_verificacion.csv")
        self.hall = _leer_csv(carpeta / "hallazgos.csv")
        self.planes = {p["Hallazgo"]: p for p in _leer_csv(carpeta / "plan_accion.csv")}
        self.seg = _leer_csv(carpeta / "seguimiento.csv")
        self.pruebas = _leer_csv(carpeta / "pruebas_registros.csv")
        self.rev = {r["N.°"]: r for r in _leer_csv(carpeta / "revision_equipo.csv")}
        self.revisado = revisado
        if revisado and not self.rev:
            raise ValueError("La ejecución no tiene revision_equipo.csv: registre primero la revisión del equipo.")
        self.sintetico = any(d.get("codigo", "").startswith("SIM-PIMS") for d in self.meta.get("documentos", []))
        # resultado de cada requisito (sigla) y hallazgos vigentes tras la revisión
        self.res = {f["Código de requisito"]: SIGLA.get(f["Resultado propuesto"], "SE") for f in self.lista}
        self.vigentes, self.descartados, self.pendientes = [], [], []
        for h in self.hall:
            dec = self.decision(h)
            h = dict(h, reqs=RE_REQ.findall(h["Requisitos"]) or [h["Requisitos"].split()[0]])
            if dec == "Descartado":
                self.descartados.append(h)
                continue
            if dec.startswith("Reclasificado a "):
                h["Clasificación"] = dec[-1]
            if revisado and dec == "Pendiente":
                self.pendientes.append(h)
            self.vigentes.append(h)
        if revisado:
            activos = {r: h["Clasificación"] for h in self.vigentes for r in h["reqs"]}
            for h in self.descartados:
                for r in h["reqs"]:
                    if r in self.res and r not in activos and self.res[r] in ("N", "O", "M"):
                        self.res[r] = "C"
            for r, c in activos.items():
                if r in self.res:
                    self.res[r] = c
        self.por_req = {}
        for h in self.vigentes:
            for r in h["reqs"]:
                self.por_req.setdefault(r, []).append(h["N.°"])

    def decision(self, h: dict) -> str:
        return self.rev.get(h["N.°"], {}).get("Revisión del equipo") or "Pendiente"

    # ---------- datos comunes ----------
    @property
    def codigo(self) -> str:
        return self.plan["codigo"]

    @property
    def estado(self) -> str:
        if not self.revisado:
            return "BORRADOR — propuesta del Agente de Auditoría; pendiente de revisión del equipo auditor"
        if self.pendientes:
            return (f"REVISADO PARCIALMENTE — {len(self.pendientes)} hallazgo(s) sin decisión del equipo; "
                    "no apto para firma hasta completar la revisión")
        return "REVISADO por el equipo auditor — listo para la aprobación del auditor líder"

    def encabezado(self, titulo: str, codigo_form: str) -> list[str]:
        revs = sorted({(r.get("Revisor", ""), r.get("Fecha", "")[:10]) for r in self.rev.values() if r.get("Revisor")})
        l = [f"# {titulo} — {self.codigo}", ""]
        if self.sintetico:
            l += ["> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.**", ""]
        l += ["| Campo | Valor |", "|---|---|",
              f"| Formulario | {codigo_form} (procedimiento FOR-PIMS-10) |",
              f"| Auditoría | {self.codigo} — {self.plan['nombre']} |",
              f"| Estado del documento | **{self.estado}** |",
              f"| Elaborado por | Agente de Auditoría v{self.meta.get('agente_version', '?')} ({self.meta.get('modelo', '?')}), "
              f"{self.meta.get('fecha', '')[:10]} — propuesta |",
              "| Revisado por | " + ("; ".join(f"{n} ({f})" for n, f in revs) if self.revisado and revs
                                    else "{{equipo auditor}}") + " |",
              f"| Aprobado por | {self.plan.get('auditor_lider', '{{auditor líder}}')} — firma: {{{{pendiente}}}} |", ""]
        return l

    def pa(self, cod_h: str) -> str:
        return cod_h.replace("HAL-", "PA-", 1) if cod_h.startswith("HAL-") and cod_h in self.planes else "—"


# ---------- FOR-PIMS-10-A3 ----------

def a3(e: Ejecucion) -> str:
    preg = _preguntas_a3()
    dda = _aplicabilidad(e.carpeta, e.meta)
    filas_rev = {}
    for h in e.hall:
        dec = e.decision(h)
        nota = e.rev.get(h["N.°"], {}).get("Nota", "")
        for r in RE_REQ.findall(h["Requisitos"]) or [h["Requisitos"].split()[0]]:
            filas_rev.setdefault(r, []).append(f"{h['N.°']}: {dec}" + (f" ({nota})" if nota else ""))

    def resultado(f):
        r = f["Código de requisito"]
        s = e.res.get(r, "SE")
        return s + (f" ({', '.join(e.por_req[r])})" if e.por_req.get(r) else "")

    def revision(f):
        if not e.revisado:
            return ""
        return "; ".join(filas_rev.get(f["Código de requisito"], [])) or "Sin hallazgo: no se revisó"

    clausulas = [f for f in e.lista if not f["Código de requisito"].startswith("A.")]
    anexo = [f for f in e.lista if f["Código de requisito"].startswith("A.")]
    l = e.encabezado("Lista de verificación de la auditoría interna del PIMS", "FOR-PIMS-10-A3")
    l += ["**Resultados:** C Conforme · N No conformidad · O Observación · M Oportunidad de mejora · "
          "SE Sin evidencia · NA No aplica. Entre paréntesis, el hallazgo que generó el resultado.", "",
          "El detalle de cada elemento (E1, E2…) y sus citas está en `lista_verificacion.csv` de la ejecución.", "",
          "## Parte 1 — Cláusulas 4 a 10", "",
          _tabla(["ID", "Pregunta de verificación", "Evidencia esperada", "Resultado",
                  "Evidencia encontrada (documento, sección o cita)", "Revisión humana"],
                 [[f["Código de requisito"], preg.get(f["Código de requisito"], (f["Requisito"], ""))[0],
                   preg.get(f["Código de requisito"], ("", "—"))[1], resultado(f), f["Evidencia encontrada"],
                   revision(f)] for f in clausulas]), "",
          "## Parte 2 — Anexo A", "",
          ("Aplicabilidad tomada de la declaración entregada como evidencia; «No consta» = el control no figura en "
           "ella (la declaración debe cubrir todos los controles: 6.1.3)." if dda else
           "No se entregó una declaración de aplicabilidad: se verificaron todos los controles."), "",
          _tabla(["ID", "Control", "Aplicable según la declaración", "Resultado", "Evidencia encontrada",
                  "Revisión humana"],
                 [[f["Código de requisito"], f["Requisito"],
                   (dda.get(f["Código de requisito"]) or dda.get(f["Código de requisito"][:4] + "x") or "No consta")
                   if dda else "—", resultado(f), f["Evidencia encontrada"], revision(f)] for f in anexo]), "",
          "## Parte 3 — Verificación de hallazgos anteriores (19011 6.7)", ""]
    ef = {"EFICAZ": "Sí", "NO EFICAZ": "No", "EN PLAZO": "En plazo (se verifica en la auditoría siguiente)"}
    l += [_tabla(["Hallazgo anterior", "Acción declarada", "Evidencia del cierre", "¿Eficaz?",
                  "Nuevo hallazgo si no es eficaz"],
                 [[s["Hallazgo"], s["Acción comprometida"], s["Evidencia"],
                   ef.get(s["Resultado"].strip("[]"), s["Resultado"]), s["Reapertura"]] for s in e.seg])
          if e.seg else "No hay hallazgos anteriores por verificar.", "",
          f"Auditor líder: {e.plan.get('auditor_lider', '')} · Fecha: {e.plan.get('fin', '')} · Firma: {{{{pendiente}}}}", ""]
    return "\n".join(l)


# ---------- FOR-PIMS-10-A4 ----------

def _conclusiones_sk04(carpeta: Path) -> str:
    ruta = carpeta / "informe_auditoria.md"
    if not ruta.exists():
        return ""
    t = ruta.read_text(encoding="utf-8")
    m = re.search(r"^## \d+\. Resumen ejecutivo, conclusiones y limitaciones.*?$\n(.*?)(?=^## \d+\. |\Z)", t, re.M | re.S)
    if not m:
        return ""
    return re.sub(r"^## ", "#### ", m.group(1).strip(), flags=re.M)


def a4(e: Ejecucion) -> str:
    grupos = [("Cláusulas 4–10", lambda r: not r.startswith("A.")), ("A.1", lambda r: r.startswith("A.1")),
              ("A.2", lambda r: r.startswith("A.2")), ("A.3", lambda r: r.startswith("A.3"))]
    nombres = {"C": "C Conforme", "N": "N No conformidad", "O": "O Observación", "M": "M Oportunidad de mejora",
               "SE": "SE Sin evidencia", "NA": "NA No aplica"}
    resumen = []
    for s, nom in nombres.items():
        fila = [sum(1 for r, v in e.res.items() if v == s and f(r)) for _, f in grupos]
        resumen.append([nom] + fila + [sum(fila)])
    # grado de cumplimiento por cláusula o tabla del Anexo A (regla, sin IA)
    grado = []
    for g in sorted({_grupo(r) for r in e.res}, key=lambda x: (x.startswith("A."), int(x) if x.isdigit() else x)):
        vals = [v for r, v in e.res.items() if _grupo(r) == g]
        n, o, se = vals.count("N"), vals.count("O"), vals.count("SE")
        txt = "No cumple" if n else "Cumple parcialmente" if (o or se) else "Cumple"
        det = ", ".join(x for x in (f"{n} N" if n else "", f"{o} O" if o else "", f"{se} SE" if se else "") if x)
        grado.append([f"Cláusula {g}" if g.isdigit() else f"Anexo A, tabla {g}", txt, det or f"{len(vals)} C"])
    seg_cont = {k: sum(1 for s in e.seg if s["Resultado"].strip("[]") == k) for k in ("EFICAZ", "NO EFICAZ", "EN PLAZO")}
    sin_exc = [p["Código"] for p in e.pruebas if p.get("Excepciones", "—") in ("—", "")]
    sin_hall = [g[0] for g in grado if g[1] == "Cumple"]
    se_lista = [r for r, v in e.res.items() if v == "SE"]
    ns = [h["N.°"] for h in e.vigentes if h["Clasificación"] == "N"]
    reabren = [f"{h['N.°']} (reabre {h['Reabre']})" for h in e.vigentes if h.get("Reabre", "—") not in ("—", "")]
    siguiente = re.sub(r"(\d{4})", lambda m: str(int(m.group(1)) + 1), e.codigo, count=1)
    cuenta = {d: sum(1 for h in e.hall if e.decision(h) == d) for d in DECISIONES}
    reclas = sum(v for k, v in cuenta.items() if k.startswith("Reclasificado"))
    cod_inf = e.codigo.replace("AUD-", "INF-AUD-", 1)

    l = e.encabezado("Informe de auditoría interna del PIMS", "FOR-PIMS-10-A4")
    l += ["| Campo | Valor |", "|---|---|", f"| Código del informe | {cod_inf} |",
          f"| Fecha del informe | {e.plan.get('fin', '')} |",
          "| Confidencialidad | Uso interno — contiene resultados de auditoría |", "",
          "## 1. Datos de la auditoría (19011 6.5.1 a–f)", "",
          _tabla(["Elemento", "Contenido"], [
              ["a) Objetivos", e.plan.get("objetivo", "")],
              ["b) Alcance (organización, unidades, procesos)", f"{e.plan.get('organizacion', '')}. {e.plan.get('alcance', '')}"],
              ["c) Cliente de la auditoría", e.plan.get("destinatarios", "")],
              ["d) Equipo auditor", f"Auditor líder: {e.plan.get('auditor_lider', '')}. {e.plan.get('equipo', '')}"],
              ["d) Participantes del auditado", "{{dueños de proceso entrevistados: completar el equipo auditor}}"],
              ["e) Fechas y lugares", f"{e.plan.get('inicio', '')} a {e.plan.get('fin', '')}; revisión documental"
               + (f"; registros con corte {e.plan['corte_registros']}" if e.plan.get("corte_registros") else "")],
              ["f) Criterios", e.plan.get("criterios", "")],
              ["Plan de auditoría de referencia", f"FOR-PIMS-10-A2 — plan {e.codigo}"]]), "",
          "## 2. Resumen de resultados", "",
          ("Resultados por requisito **después de la revisión del equipo** (los descartados cuentan como C)."
           if e.revisado else "Resultados por requisito propuestos por el agente."), "",
          _tabla(["Resultado"] + [g for g, _ in grupos] + ["Total"], resumen), "",
          "## 3. Hallazgos (19011 6.5.1 g)", ""]
    if e.revisado and e.pendientes:
        l += [f"> {len(e.pendientes)} hallazgo(s) siguen «Pendiente» en la revisión del equipo y se marcan con ⚠.", ""]
    l += [_tabla(["Código", "Clase", "Requisito", "Descripción", "Evidencia", "Proceso / responsable",
                  "Referencia al plan de acción"],
                 [[h["N.°"] + (" ⚠" if h in e.pendientes else ""), h["Clasificación"],
                   h["Requisitos"] + (f" (reabre {h['Reabre']})" if h.get("Reabre", "—") not in ("—", "") else ""),
                   h["Descripción"], h["Evidencia"], e.planes.get(h["N.°"], {}).get("Responsable", "—"),
                   e.pa(h["N.°"])] for h in e.vigentes]) if e.vigentes else "Sin hallazgos.", "",
          "Los planes de acción (corrección, acción correctiva, fecha compromiso y verificación de eficacia) están en "
          "`plan_accion.csv` de la ejecución; las no conformidades se entregan a Acciones Correctivas (FOR-PIMS-25).", "",
          "## 4. Seguimiento de auditorías anteriores", "",
          (f"Se verificaron {len(e.seg)} hallazgos anteriores (detalle en FOR-PIMS-10-A5): {seg_cont['EFICAZ']} con acción "
           f"eficaz, {seg_cont['NO EFICAZ']} no eficaces (se reabren) y {seg_cont['EN PLAZO']} aún en plazo."
           if e.seg else "No había hallazgos anteriores por verificar."), "",
          "## 5. Conclusiones (19011 6.5.1 h–i)", "",
          "**Grado de cumplimiento de los criterios** (regla: con alguna N, «no cumple»; con O o SE, «cumple "
          "parcialmente»):", "", _tabla(["Cláusula o tabla", "Grado", "Detalle"], grado), ""]
    sk04 = _conclusiones_sk04(e.carpeta)
    if sk04:
        l += ["**Conclusión de la auditoría** (propuesta redactada por SK-04"
              + ("; sus cifras son las de la propuesta del agente, las revisadas están en la sección 2" if e.revisado else "")
              + "):", "", sk04, ""]
    else:
        l += ["- **Conclusión de la auditoría:** {{redactar el auditor líder}}", ""]
    l += [f"- **Buenas prácticas identificadas:** "
          + ("; ".join(x for x in (("requisitos sin hallazgos en " + ", ".join(sin_hall)) if sin_hall else "",
                                   ("pruebas sobre registros sin excepciones: " + ", ".join(sin_exc)) if sin_exc else "") if x)
             or "{{completar el equipo auditor}}") + ".",
          f"- **Recomendaciones de mejora:** atender primero las {len(ns)} no conformidades"
          + (f" y los hallazgos que reabren uno anterior ({', '.join(reabren)})" if reabren else "")
          + "; los planes propuestos están en la sección 3.",
          f"- **Implicaciones para el programa y las auditorías siguientes:** verificar en {siguiente} la eficacia de "
          f"los planes de acción de esta auditoría"
          + (f" y el cierre de {', '.join(s['Hallazgo'] for s in e.seg if s['Resultado'].strip('[]') == 'EN PLAZO')} (en plazo)"
             if seg_cont["EN PLAZO"] else "") + "; actualizar FOR-PIMS-10-A1 con estos resultados.", "",
          "## 6. Limitaciones y opiniones divergentes (19011 6.5.1 j–k)", "",
          "- **Áreas del alcance no cubiertas y su justificación:** la auditoría fue documental y con pruebas sobre los "
          "registros de la BD-PIMS-UNSA; no incluyó entrevistas ni verificación en campo."
          + (f" Requisitos sin evidencia ({len(se_lista)}): {', '.join(se_lista)}." if se_lista else "")]
    if e.revisado:
        divergentes = [f"{h['N.°']}: {e.decision(h)}" + (f" — {e.rev[h['N.°']].get('Nota')}" if e.rev.get(h["N.°"], {}).get("Nota") else "")
                       for h in e.hall if e.decision(h) == "Descartado" or e.decision(h).startswith("Reclasificado")]
        l += ["- **Decisiones del equipo sobre las propuestas del agente:** " + ("; ".join(divergentes) or "ninguna "
              "propuesta descartada ni reclasificada") + ".",
              "- **Opiniones divergentes no resueltas con el auditado:** {{ninguna / detalle (reunión de cierre)}}"]
    else:
        l += ["- **Opiniones divergentes no resueltas entre el equipo auditor y el auditado:** {{completar después de "
              "la reunión de cierre}}"]
    l += ["- **Declaración de muestreo:** la revisión documental se basa en una muestra de la información disponible; "
          "existe el riesgo de que la evidencia examinada no sea representativa."
          + (" Las pruebas sobre registros cubrieron la población completa de cada tabla a la fecha de corte "
             "(19011 6.4.7)." if e.pruebas else ""), "",
          "## 7. Uso del Agente de Auditoría (transparencia, ISO/IEC 42001 A.8.2)", "",
          _tabla(["Elemento", "Valor"], [
              ["Versión del agente y modelo", f"v{e.meta.get('agente_version', '?')} · {e.meta.get('modelo', '?')}"],
              ["Carpeta de la ejecución", f"resultados_agente/{e.carpeta.name}"],
              ["Propuestas del agente revisadas", f"{sum(cuenta.values())} de {len(e.hall)}"
               if e.revisado else f"0 de {len(e.hall)} (borrador)"],
              ["Propuestas confirmadas / reclasificadas / descartadas",
               f"{cuenta['Confirmado']} / {reclas} / {cuenta['Descartado']}" if e.revisado else "— (borrador)"],
              ["Detalle técnico", "Metodología, pruebas sobre registros, cambios entre versiones y controles de "
               "ISO/IEC 42001: `informe_auditoria.md` de la ejecución"],
              ["Declaración", "Los resultados del agente son propuestas. Este informe refleja el juicio del equipo "
               "auditor solo cuando su estado es «REVISADO» y lo firma el auditor líder."]]), "",
          "## 8. Distribución y firma", "",
          f"Destinatarios: {e.plan.get('destinatarios', '')}; alta dirección (27701 9.2.2 c).", "",
          "| Auditor líder | Fecha | Firma |", "|---|---|---|",
          f"| {e.plan.get('auditor_lider', '')} | {{{{AAAA-MM-DD}}}} | {{{{firma}}}} |", ""]
    return "\n".join(l)


# ---------- FOR-PIMS-10-A5 ----------

def a5(e: Ejecucion) -> str:
    filas = []
    for s in e.seg:
        r = s["Resultado"].strip("[]")
        m = re.search(r"al (\d+) ?%", s["Evidencia"])
        avance = m.group(1) if m else ("100" if r in ("EFICAZ", "NO EFICAZ") else "—")
        est_acc = "C" if avance == "100" else "P" if avance not in ("—", "0") else "O"
        estado = {"EFICAZ": "Cerrado", "NO EFICAZ": f"Reabierto ({s['Reapertura']})", "EN PLAZO": "Abierto"}.get(r, r)
        filas.append([s["Hallazgo"], s["Auditoría"], s["Clasificación"], s["Requisito (edición)"],
                      _corto(s["Acción comprometida"], 160), e.pa(s["Hallazgo"]) if s["Hallazgo"] in e.planes else "—",
                      s["Plazo"], est_acc, avance, e.codigo if r != "EN PLAZO" else "—",
                      {"EFICAZ": "Sí", "NO EFICAZ": "No"}.get(r, "—"), estado])
    for h in e.vigentes:
        p = e.planes.get(h["N.°"], {})
        filas.append([h["N.°"] + (" ⚠" if h in e.pendientes else ""), e.codigo, h["Clasificación"],
                      f"{h['Requisitos']} (ISO/IEC 27701:2025)", _corto(h["Descripción"]), e.pa(h["N.°"]),
                      p.get("Fecha compromiso", "—"), p.get("Estado", "O"), p.get("Avance", "0"), "—", "—", "Abierto"])
    nuevos = {k: sum(1 for h in e.vigentes if h["Clasificación"] == k) for k in "NOM"}
    cont = {k: sum(1 for s in e.seg if s["Resultado"].strip("[]") == k) for k in ("EFICAZ", "NO EFICAZ")}
    anio = e.codigo.split("-")[1] if e.codigo.count("-") >= 2 else str(date.today().year)
    l = e.encabezado("Seguimiento de hallazgos entre auditorías", "FOR-PIMS-10-A5")
    l += [f"Actualizado al {e.plan.get('fin', '')}, después de {e.codigo}. Responsable: Jefe(a) de la OPDP.", "",
          "Estado de la acción: O abierta · P en progreso · C cerrada. «Verificado en» = auditoría que verificó la "
          "eficacia. Los hallazgos de años anteriores ya cerrados están en la BD-PIMS-UNSA "
          "(`core_auditfinding`) y en las versiones previas de este registro.", "",
          "## 1. Registro de hallazgos", "",
          _tabla(["Código", "Auditoría de origen", "Clase", "Requisito (edición)", "Descripción breve",
                  "Plan de acción", "Fecha comprometida", "Estado de la acción (O/P/C)", "Avance %", "Verificado en",
                  "¿Eficaz?", "Estado del hallazgo"], filas), "",
          "## 2. Indicadores para la revisión por la dirección (27701 9.3.2 d)", "",
          _tabla(["Año", "Hallazgos abiertos al inicio", "Nuevos N / O / M", "Cerrados eficaces", "Reabiertos",
                  "Tiempo medio de cierre (días)"],
                 [[anio, len(e.seg), f"{nuevos['N']} / {nuevos['O']} / {nuevos['M']}", cont["EFICAZ"], cont["NO EFICAZ"],
                   "{{calcular con core_auditactionplan.closed_at}}"]]), "",
          "Estos indicadores se envían al Agente de Indicadores.", ""]
    return "\n".join(l)


def generar(carpeta: Path, revisado: bool = False) -> dict[str, str]:
    """{nombre de archivo: contenido} de los tres formularios."""
    e = Ejecucion(Path(carpeta), revisado)
    suf = "revisado" if revisado else "borrador"
    return {f"FOR-PIMS-10-A3_Lista_de_verificacion_{e.codigo}_{suf}.md": a3(e),
            f"FOR-PIMS-10-A4_Informe_de_auditoria_{e.codigo}_{suf}.md": a4(e),
            f"FOR-PIMS-10-A5_Seguimiento_de_hallazgos_{e.codigo}_{suf}.md": a5(e)}


def escribir(carpeta: Path, destino: Path, revisado: bool = False) -> list[Path]:
    destino.mkdir(parents=True, exist_ok=True)
    out = []
    for nombre, texto in generar(carpeta, revisado).items():
        (destino / nombre).write_text(texto, encoding="utf-8")
        out.append(destino / nombre)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("carpeta")
    ap.add_argument("--revisado", action="store_true", help="aplica revision_equipo.csv")
    ap.add_argument("--salida", help="carpeta de salida (por defecto <carpeta>/formularios_pims)")
    a = ap.parse_args()
    coinciden = sorted(glob.glob(a.carpeta))  # PowerShell no expande comodines
    carpeta = Path(coinciden[-1] if coinciden else a.carpeta)
    try:
        for p in escribir(carpeta, Path(a.salida) if a.salida else carpeta / "formularios_pims", a.revisado):
            print(p)
    except ValueError as ex:
        print(ex)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
