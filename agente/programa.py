"""Programa de auditoría plurianual basado en riesgos (ISO 19011:2026 cl. 5; ISO/IEC 27701:2025 9.2.2; C1).

Determinista (sin IA): se calcula con la BD-PIMS-UNSA.
1. Programa ejecutado: auditorías de core_audit con sus hallazgos y seguimientos.
2. Hallazgos recurrentes: cadenas «reabre HAL-…».
3. Priorización de los procesos: riesgos altos y críticos del periodo vigente (agente de Riesgos), incidentes de
   los últimos 24 meses (agente de Incidentes), hallazgos abiertos y años desde la última auditoría del proceso.
4. Propuesta para los años siguientes hasta la próxima recertificación.
Es una propuesta: la aprueba la Oficina de Gestión de la Calidad y la revisa el comité (FOR-PIMS-10-A1).

Uso: python -m agente.programa [--fecha AAAA-MM-DD] [--hasta 2028] [--salida archivo.md]
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from agente.bd import BD, anonimizar  # noqa: E402

# Palabras clave para asignar riesgos e incidentes a procesos (texto del riesgo o del incidente y su dueño).
# Un riesgo puede tocar más de un proceso. Lo que no coincide queda como «transversal».
PALABRAS = [
    ("PR-O03", r"bienestar|salud|socioecon|psicol"),
    ("PR-O04", r"egresad|bolsa de trabajo|graduad"),
    ("PR-O01", r"admisi|postulant"),
    ("PR-O05", r"investigaci"),
    ("PR-O06", r"arco|trámite|solicitud"),
    ("PR-O07", r"idiomas|convenio"),
    ("PR-O02", r"académic|matrícula|aulas virtuales|notas|estudiantes?\b"),
    ("PR-S01", r"recursos humanos|planilla|legajo|del personal"),
    ("PR-S02", r"correo|credencial|phishing|\boti\b|servidor|nube|doble factor|ransomware|respaldo|cuenta"),
    ("PR-E01", r"opdp|pims|reglamento|transición"),
]
PESO_SEVERIDAD = {"C": 3, "H": 2}


def _procesos_de(texto: str) -> list[str]:
    t = texto.lower()
    return [p for p, rx in PALABRAS if re.search(rx, t)]


def _norma(nombre: str) -> str:
    return nombre.split("—")[-1].strip() if "—" in nombre else "—"


def _lider(texto: str | None, personas: dict) -> str:
    """C7: «Nombre (cargo, unidad)» -> «cargo, unidad» (sin nombres, C8). Si no empieza con un nombre, se deja."""
    t = (texto or "—").strip()
    for nombre in personas:
        if t.startswith(nombre + " ("):
            return t[len(nombre) + 2:].removesuffix(")")
    return anonimizar(t, personas)


def priorizacion(bd: BD, fecha: str) -> list[dict]:
    procesos = {p["code"]: p for p in bd.procesos()}
    nombre_a_codigo = {p["name"]: c for c, p in procesos.items()}
    filas = {c: {"codigo": c, "nombre": p["name"], "riesgos": [], "incidentes": [], "hallazgos": [], "ultima": None}
             for c, p in procesos.items()}
    for r in bd.riesgos(fecha):
        if r["controlled_severity"] in PESO_SEVERIDAD and r["status"] != "C":
            for c in _procesos_de(f"{r['description']} {r['risk_owner']}"):
                filas[c]["riesgos"].append(f"{r['risk_code']} ({r['controlled_severity']})")
    desde = f"{int(fecha[:4]) - 2}{fecha[4:]}"
    for i in bd.incidentes(desde, fecha):
        for c in _procesos_de(f"{i.get('title') or ''} {i.get('affected_treatment') or ''}"):
            filas[c]["incidentes"].append(i["incident_code"])
    auds = [a for a in bd.auditorias() if a["end_date"] <= fecha]
    for a in auds:
        for it in bd.items(a["id"]):
            c = nombre_a_codigo.get(it["process"])
            if c:
                filas[c]["ultima"] = max(filas[c]["ultima"] or "", a["end_date"][:4])
    items_por_aud = {a["audit_code"]: {it["position"]: it for it in bd.items(a["id"])} for a in auds}
    for h in bd.hallazgos(antes_de=fecha):
        if h["estado"] in ("Abierto", "Pendiente de verificación"):
            it = None
            for f in bd.tabla("core_auditfinding"):
                if f["description"].startswith(h["codigo"]):
                    m = re.search(r"· ítem (\d+) —", f["description"])
                    it = items_por_aud.get(h["auditoria"], {}).get(int(m.group(1))) if m else None
                    break
            c = nombre_a_codigo.get(it["process"]) if it else None
            if c:
                filas[c]["hallazgos"].append(h["codigo"])
    anio = int(fecha[:4])
    for f in filas.values():
        anios = anio - int(f["ultima"]) if f["ultima"] else None
        f["anios"] = anios
        f["puntaje"] = (sum(PESO_SEVERIDAD[x[-2]] for x in f["riesgos"]) + len(f["incidentes"])
                        + 2 * len(f["hallazgos"]) + (3 if anios is None else 2 if anios >= 2 else 1 if anios == 1 else 0))
        f["prioridad"] = "Alta" if f["puntaje"] >= 6 else "Media" if f["puntaje"] >= 3 else "Baja"
    return sorted(filas.values(), key=lambda f: (-f["puntaje"], f["codigo"]))


def generar(bd: BD, fecha: str | None = None, hasta: int = 2028) -> str:
    fecha = fecha or date.today().isoformat()
    personas = bd.personas()
    anio = int(fecha[:4])
    l = ["# Programa de auditoría plurianual del PIMS — propuesta del agente", "",
         "> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Propuesta calculada con la BD-PIMS-UNSA (sin IA). "
         "La aprueba la Oficina de Gestión de la Calidad y la revisa el comité (FOR-PIMS-10-A1). "
         f"Fecha de corte: {fecha}.", "",
         "Base: ISO 19011:2026 cl. 5 (programa basado en riesgos) e ISO/IEC 27701:2025 9.2.2. Convención C1: el "
         "programa es el conjunto de filas de `core_audit`; `AUD-AAAA-001` interna anual y `AUD-AAAA-002` externa "
         "del ciclo trienal.", "",
         "## 1. Programa ejecutado", "",
         "| Código | Tipo | Norma principal | Fechas | Auditor líder | Hallazgos N / O / M | Seguimientos (eficaz / no eficaz / en plazo) | Estado |",
         "|---|---|---|---|---|---|---|---|"]
    for a in bd.auditorias():
        hs = bd.hallazgos_de(a["id"])
        cnt = {k: sum(1 for h in hs if h["classification"] == k) for k in "NOM"}
        segs = [i["textual_evidence"] or "" for i in bd.items(a["id"]) if i["standard"] == "Seguimiento ISO 19011 6.7"]
        s = [sum(1 for t in segs if t.startswith(f"[{e}]")) for e in ("EFICAZ", "NO EFICAZ", "EN PLAZO")]
        estado = {"C": "Cerrada", "R": "En curso", "P": "Planificada"}.get(a["status"], a["status"])
        l.append(f"| {a['audit_code']} | {'Interna' if a['audit_type'] == 'I' else 'Externa'} | {_norma(a['name'])} | "
                 f"{a['start_date']} a {a['end_date']} | {_lider(a['lead_auditor'], personas)} | "
                 f"{cnt['N']} / {cnt['O']} / {cnt['M']} | {s[0]} / {s[1]} / {s[2]} | {estado} |")

    hs = bd.hallazgos(antes_de=fecha)
    por_codigo = {h["codigo"]: h for h in hs}
    cadenas = []
    for h in hs:
        if h["reabre"] or not h["reabierto_por"]:
            continue
        c, x = [h["codigo"]], h
        while x and x["reabierto_por"]:
            c.append(x["reabierto_por"])
            x = por_codigo.get(x["reabierto_por"])
        cadenas.append((c, x["estado"] if x else "—", h["descripcion"]))
    l += ["", "## 2. Hallazgos recurrentes (reabiertos)", "",
          "Un hallazgo se reabre cuando la verificación de la auditoría siguiente no encuentra la acción eficaz (C5).", ""]
    if cadenas:
        l += ["| Cadena | Estado del último | Tema |", "|---|---|---|"]
        l += [f"| {' → '.join(c)} | {e} | {d} |" for c, e, d in cadenas]
    else:
        l.append("Ninguno.")
    abiertos = [h for h in hs if h["estado"] in ("Abierto", "Pendiente de verificación")]
    l += ["", f"**Hallazgos por verificar en la próxima auditoría:** "
              f"{', '.join(h['codigo'] + ' (' + h['estado'].lower() + ')' for h in abiertos) or 'ninguno'}.", ""]

    prio = priorizacion(bd, fecha)
    per = bd.periodo_de_riesgos(fecha)
    l += ["## 3. Priorización de los procesos", "",
          f"Puntaje = riesgos del periodo «{per['name'] if per else '—'}» sin cerrar (crítico 3, alto 2) + incidentes "
          "de los últimos 24 meses (1 c/u) + hallazgos abiertos o por verificar (2 c/u) + años desde la última "
          "auditoría del proceso (1 año: 1 · 2 o más: 2 · nunca: 3). Alta ≥ 6 · Media 3–5 · Baja < 3.", "",
          "| Proceso | Riesgos altos/críticos | Incidentes (24 meses) | Hallazgos abiertos | Última auditoría | Puntaje | Prioridad |",
          "|---|---|---|---|---|---|---|"]
    l += [f"| {f['codigo']} {f['nombre']} | {', '.join(f['riesgos']) or '—'} | {', '.join(f['incidentes']) or '—'} | "
          f"{', '.join(f['hallazgos']) or '—'} | {f['ultima'] or 'nunca'} | {f['puntaje']} | {f['prioridad']} |" for f in prio]
    l += ["", "La asignación de riesgos e incidentes a procesos es por palabras clave (`agente/programa.py`, PALABRAS): "
              "el equipo auditor la revisa.", ""]

    altas = [f"{f['codigo']} {f['nombre']}" for f in prio if f["prioridad"] == "Alta"]
    medias = [f"{f['codigo']} {f['nombre']}" for f in prio if f["prioridad"] == "Media"]
    l += ["## 4. Propuesta de programa", "",
          "| Código | Tipo | Criterios | Alcance y profundidad | Equipo |", "|---|---|---|---|---|"]
    proximo_ciclo = 2019 + 3 * ((max(anio, 2019) - 2019) // 3 + 1)
    for y in range(anio if date.fromisoformat(fecha) < date(anio, 9, 1) else anio + 1, hasta + 1):
        crit = "ISO/IEC 27701:2025 cl. 4–10 y Anexo A; Ley N.° 29733 y D.S. N.° 016-2024-JUS; documentos del PIMS"
        alc = (f"Todo el alcance del PIMS. Profundidad alta (muestreo de registros y entrevistas): "
               f"{'; '.join(altas) or 'ninguno'}. Profundidad media: {'; '.join(medias) or 'ninguno'}. "
               f"Seguimiento de los hallazgos abiertos.")
        eq = "Auditor líder de la Oficina de Gestión de la Calidad, independiente de los procesos auditados (FOR-PIMS-10 §5); apoyo del agente de auditoría"
        l.append(f"| AUD-{y}-001 | Interna | {crit} | {alc} | {eq} |")
        if y == proximo_ciclo:
            l.append(f"| AUD-{y}-002 | Externa (recertificación, ciclo {(y - 2019) // 3 + 1}) | {crit} | Todo el alcance | "
                     "Organismo de certificación. El agente no la produce: la lee como insumo y sigue sus hallazgos |")
    l += ["", "La priorización se recalcula cada año con el periodo de riesgos vigente; los procesos de prioridad "
              "alta deben auditarse cada año (FOR-PIMS-10-A1).", ""]
    return "\n".join(l)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--fecha", default=None)
    ap.add_argument("--hasta", type=int, default=2028)
    ap.add_argument("--salida", default=None)
    a = ap.parse_args()
    texto = generar(BD(), a.fecha, a.hasta)
    if a.salida:
        Path(a.salida).write_text(texto, encoding="utf-8")
        print(f"Programa guardado en {a.salida}")
    else:
        print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
