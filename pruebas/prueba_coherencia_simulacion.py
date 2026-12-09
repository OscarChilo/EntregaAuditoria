"""Pruebas de coherencia de la simulación 2019–2026 (documentos SIM-PIMS, BD-PIMS-UNSA y formularios). Sin red.

Comprueba que los documentos, los volcados SQL y los módulos de datos digan lo mismo, y que los vacíos sembrados
sigan en su lugar. Es una prueba del equipo, no código del agente: el agente nunca lee los módulos de datos ni la clave.

Uso: python pruebas/prueba_coherencia_simulacion.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "bd_pims_unsa"))
sys.path.insert(0, str(RAIZ / "simulacion"))

import registros_anexo_a_datos as RA  # noqa: E402
import simulacion_2019_2026_datos as D  # noqa: E402
from agente.bd import BD  # noqa: E402

DOCS = RAIZ / "simulacion" / "documentos"
ok, fallas = 0, []


def chequear(cond: bool, texto: str) -> None:
    global ok
    if cond:
        ok += 1
    else:
        fallas.append(texto)


def doc(codigo: str) -> str:
    return next(DOCS.glob(f"{codigo}_*.md")).read_text(encoding="utf-8")


def en_plazo(anio: int, hasta: str) -> int:
    r = [a for a in RA.ARCO if a["recibido"][:4] == str(anio) and a["respuesta"] and a["respuesta"] <= hasta]
    return round(100 * sum(a["habiles"] <= 10 for a in r) / len(r))


# 1. OBJ-1 (SIM-PIMS-06) = cumplimiento de plazo del registro ARCO-P (SIM-PIMS-25 / core_arcorequest)
gen = (RAIZ / "simulacion" / "generar_documentos_SIM-PIMS_2019-2026.py").read_text(encoding="utf-8")
obj = {int(y): int(v) for y, v in re.findall(r"(\d{4}): \((\d+), \d+, \d+, \d\)", gen)}
for anio in (2022, 2023, 2024, 2025):
    chequear(abs(en_plazo(anio, f"{anio + 1}-01-31") - obj[anio]) <= 1, f"OBJ-1 {anio}: SIM-PIMS-06 {obj[anio]} % ≠ registro ARCO-P")
chequear(en_plazo(2026, "2026-09-30") == 97, "OBJ-1 al T3 de 2026 ≠ 97 % (SIM-PIMS-06 v3.1)")
chequear("| OBJ-1 | 97 % | ≥ 95 % | En meta |" in doc("SIM-PIMS-06"), "SIM-PIMS-06 v3.1 ya no declara OBJ-1 = 97 %")

# 2. ARCO-P: respondidas antes del corte; pendientes dentro del plazo al corte
for a in RA.ARCO:
    if a["respuesta"]:
        chequear(a["respuesta"] <= RA.CORTE, f"{a['code']} respondida después del corte")
    else:
        chequear(RA._habil(__import__("datetime").date.fromisoformat(a["recibido"]), 10).isoformat() >= RA.CORTE,
                 f"{a['code']} pendiente y ya vencida al corte")

# 3. Riesgos 2026: 24 = 2 extremos, 4 altos, 12 medios, 6 bajos (SIM-PIMS-05 y SIM-PIMS-29)
nivel = lambda p: "E" if p >= 12 else "A" if p >= 8 else "M" if p >= 4 else "B"  # noqa: E731
r26 = [r for r in D.RIESGOS if r[0] == 2026]
cuenta = {k: sum(nivel(r[4] * r[5]) == k for r in r26) for k in "EAMB"}
chequear(len(r26) == 24 and cuenta == {"E": 2, "A": 4, "M": 12, "B": 6}, f"riesgos 2026: {len(r26)} {cuenta}")
chequear("2 extremos, 4 altos, 12 medios y 6 bajos" in doc("SIM-PIMS-05"), "SIM-PIMS-05 v3.1 con otro conteo de riesgos")
chequear("2 extremos, 4 altos, 12 medios y 6 bajos" in doc("SIM-PIMS-29"), "SIM-PIMS-29 v3.1 con otro conteo de riesgos")

# 4. Fechas de los proveedores = historia de hallazgos (HAL-2020-002, HAL-2021-002, HAL-2024-002, HAL-2025-001)
enc = {e[0]: e for e in RA.ENCARGADOS}
chequear(enc["ENC-01"][4] < "2020-05-01" and "2021-03-30" in enc["ENC-01"][6], "ENC-01: adopción 2020-04 y adenda 2021-03-30")
chequear(enc["ENC-02"][4][:7] == "2025-02", "ENC-02: cambio de proveedor en 2025-02 (HAL-2025-001)")
chequear(enc["ENC-03"][4][:7] == "2024-03", "ENC-03: correo migrado en 2024-03 (HAL-2024-002)")
hist23 = (DOCS / "historico")
v11 = next(hist23.glob("SIM-PIMS-23_*_v1.1_2021.md")).read_text(encoding="utf-8")
chequear("Solo la Escuela de Posgrado" in v11 or "solo la Escuela de Posgrado" in v11, "SIM-PIMS-23 v1.1: la adenda cubre solo Posgrado")

# 5. Vacíos sembrados del bloque 3 y 4 en su lugar (sin leer la clave)
d21 = doc("SIM-PIMS-21")
for c in ("C-017", "C-020", "C-022", "C-024"):
    fila = next((l for l in d21.splitlines() if l.startswith(f"| {c} |")), "")
    chequear("| — | Otorgado |" in fila, f"S-15: {c} debería figurar sin evidencia")
chequear("| ACT-SRV-003 | Telepsicología (videoconsultas y fichas en línea) | — | — | — | — | — | — |" in doc("SIM-PIMS-22"), "S-16: EIPD de telepsicología")
chequear("| OBJ-3 | — | 30 % | — | 60 % | — |" in doc("SIM-PIMS-32"), "S-17: OBJ-3 sin T2, fuente ni análisis")
chequear("| ACT-INF-005 | RAT-06 | Base de egresados y bolsa de trabajo | — | — |" in doc("SIM-PIMS-26"),
         "S-08 replicado en la tabla de conservación")

# 6. Todos los documentos (vigentes e históricos) llevan el rótulo y ninguno filtra etiquetas de la clave
fuga = re.compile(r"(?<![A-Z])S-\d\d\b|sembrad|(?<![A-Z-])A-\d\d\b")
todos = list(DOCS.glob("SIM-PIMS-*.md")) + list((DOCS / "historico").glob("SIM-PIMS-*.md"))
chequear(len(todos) == sum(len(d["versiones"]) for d in D.DOCUMENTOS), f"{len(todos)} archivos ≠ versiones de DOCUMENTOS")
for p in todos:
    t = p.read_text(encoding="utf-8")
    chequear("DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA" in t, f"{p.name} sin rótulo")
    chequear(not fuga.search(t), f"{p.name} contiene una etiqueta de la clave")

# 7. Cada formulario FOR-PIMS que cita su versión poblada apunta a un documento existente
for f in (RAIZ / "formularios").glob("FOR-PIMS-*.md"):
    m = re.search(r"Versión poblada de demostración: ([^\n]+)", f.read_text(encoding="utf-8"))
    for cod in re.findall(r"SIM-PIMS-\d\d", m.group(1) if m else ""):
        chequear(any(DOCS.glob(f"{cod}_*.md")), f"{f.name} cita {cod}, que no existe")

# 8. La BD que lee el agente coincide con los módulos de datos
bd = BD()
chequear(len(bd.tabla("core_arcorequest")) == len(RA.ARCO), "core_arcorequest ≠ registro ARCO-P")
chequear(len(bd.tabla("core_consent")) == len(RA.CONSENTIMIENTOS), "core_consent ≠ consentimientos")
chequear(len(bd.tabla("core_asset")) == len(RA.ACTIVOS), "core_asset ≠ activos")
chequear(len(bd.tabla("core_documentversion")) == len(todos), "core_documentversion ≠ archivos SIM-PIMS")
chequear(sum(1 for r in bd.tabla("core_riskevaluation")) == len(D.RIESGOS), "core_riskevaluation ≠ riesgos")

print(f"OK {ok} · FALLAS {len(fallas)}")
for f in fallas:
    print(" -", f)
sys.exit(1 if fallas else 0)
