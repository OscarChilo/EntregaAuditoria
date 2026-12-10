"""Pruebas sin red de agente/formularios_pims.py (FOR-PIMS-10-A3, A4 y A5 llenos).

Usa una copia temporal de la ejecución 19 (no modifica resultados_agente/) y una revisión del equipo inventada.
Ejecutar:  .\\.venv\\Scripts\\python.exe -X utf8 pruebas\\prueba_formularios.py
"""

import csv
import re
import shutil
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from agente import formularios_pims as fp  # noqa: E402

ok = fallas = 0


def comprobar(cond: bool, texto: str) -> None:
    global ok, fallas
    if cond:
        ok += 1
    else:
        fallas += 1
        print("FALLA:", texto)


def filas(texto: str, patron: str) -> list[list[str]]:
    return [[x.strip() for x in l.strip().strip("|").split("|")] for l in texto.splitlines() if re.match(patron, l)]


origen = sorted(RAIZ.glob("resultados_agente/ejecucion19_*"))[-1]
tmp = Path(tempfile.mkdtemp())
c = tmp / origen.name
shutil.copytree(origen, c, ignore=shutil.ignore_patterns("llamadas"))
hall = list(csv.DictReader((c / "hallazgos.csv").open(encoding="utf-8-sig")))
lista = list(csv.DictReader((c / "lista_verificacion.csv").open(encoding="utf-8-sig")))

# ---------- borrador ----------
b = fp.generar(c)
comprobar(len(b) == 3 and all(n.endswith("_borrador.md") for n in b), "tres formularios borrador")
a3, a4, a5 = (b[next(n for n in b if k in n)] for k in ("A3", "A4", "A5"))
for nombre, texto in (("A3", a3), ("A4", a4), ("A5", a5)):
    comprobar("DOCUMENTO SINTÉTICO" in texto, f"{nombre}: rótulo de documento sintético")
    comprobar("BORRADOR" in texto, f"{nombre}: estado borrador")
    comprobar(f"FOR-PIMS-10-{nombre}" in texto, f"{nombre}: código del formulario")
comprobar(len(filas(a3, r"\| \d{1,2}(\.\d+)+ \|")) == 30, "A3: 30 requisitos de las cláusulas 4–10")
comprobar(len(filas(a3, r"\| A\.\d")) == 78, "A3: 78 controles del Anexo A")
f41 = next(f for f in filas(a3, r"\| 4\.1 \|"))
comprobar("rol de la UNSA" in f41[1], "A3: la pregunta sale de la plantilla")
comprobar(all(f[-1] == "" for f in filas(a3, r"\| (\d|A\.)")), "A3 borrador: la revisión humana queda en blanco")
apl = [f[2] for f in filas(a3, r"\| A\.\d")]
comprobar(apl.count("Sí (SIM-PIMS-05)") == 23 and apl.count("No (SIM-PIMS-05)") == 1,
          "A3: aplicabilidad tomada de la declaración (A.2.x cubre la tabla A.2)")
n_h = sum(1 for f in filas(a3, r"\| (\d|A\.)") if "(HAL-" in f[3 if f[0].startswith("A.") else 3])
comprobar(n_h > 0, "A3: el resultado remite al hallazgo")
resumen = {f[0]: f for f in filas(a4, r"\| (C|N|O|M|SE|NA) ")}
comprobar(sum(int(f[-1]) for f in resumen.values()) == len(lista), "A4: el resumen suma todos los requisitos")
comprobar(int(resumen["N No conformidad"][-1]) == sum(1 for f in lista if f["Resultado propuesto"] == "N"),
          "A4: N del resumen = N de la lista de verificación")
comprobar(len(filas(a4, r"\| HAL-2026-")) == len(hall), "A4: todos los hallazgos del agente en el borrador")
comprobar("INF-AUD-2026-001" in a4 and "PA-2026-001" in a4, "A4: código del informe y referencia al plan")
comprobar("Grado de cumplimiento" in a4 and "#### Conclusiones" in a4, "A4: grado de cumplimiento y conclusión de SK-04")
comprobar("{{firma}}" in a4, "A4: la firma queda para el auditor líder")
seg = {f[0]: f for f in filas(a5, r"\| HAL-2025-")}
comprobar(len(seg) == 5, "A5: los 5 hallazgos de 2025")
comprobar(seg["HAL-2025-001"][-1] == "Abierto" and seg["HAL-2025-E02"][-1].startswith("Reabierto"),
          "A5: estado del hallazgo según el seguimiento")
comprobar(seg["HAL-2025-001"][8] == "60", "A5: avance tomado de la evidencia de la regla")

# ---------- revisado ----------
try:
    fp.generar(c, revisado=True)
    comprobar(False, "sin revision_equipo.csv debe fallar")
except ValueError:
    comprobar(True, "")
desc, recl = hall[0]["N.°"], hall[1]["N.°"]
cl_recl = "O" if hall[1]["Clasificación"] != "O" else "N"
with (c / "revision_equipo.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["N.°", "Clasificación", "Revisión del equipo", "Nota", "Revisor", "Fecha"])
    w.writeheader()
    for i, h in enumerate(hall):
        dec = "Descartado" if h["N.°"] == desc else f"Reclasificado a {cl_recl}" if h["N.°"] == recl else \
            "Pendiente" if i == len(hall) - 1 else "Confirmado"
        w.writerow({"N.°": h["N.°"], "Clasificación": h["Clasificación"], "Revisión del equipo": dec,
                    "Nota": "nota de prueba" if dec != "Confirmado" else "", "Revisor": "Auditora de Prueba",
                    "Fecha": "2026-12-09T20:00"})
r = fp.generar(c, revisado=True)
r3, r4, r5 = (r[next(n for n in r if k in n)] for k in ("A3", "A4", "A5"))
comprobar("REVISADO PARCIALMENTE" in r4 and "no apto para firma" in r4, "revisado con un pendiente: no apto para firma")
comprobar("Auditora de Prueba (2026-12-09)" in r4, "revisado: nombre y fecha de quien revisó")
cods = [f[0].replace(" ⚠", "") for f in filas(r4, r"\| HAL-2026-")]
comprobar(desc not in cods and len(cods) == len(hall) - 1, "revisado: el descartado sale del informe")
comprobar(next(f for f in filas(r4, r"\| HAL-2026-") if f[0] == recl)[1] == cl_recl, "revisado: la reclasificación")
comprobar(any(f[0].endswith("⚠") for f in filas(r4, r"\| HAL-2026-")), "revisado: el pendiente se marca con ⚠")
comprobar(f"{desc}: Descartado — nota de prueba" in r4, "revisado: las decisiones del equipo en la sección 6")
comprobar("1 / 1" in r4.split("Propuestas confirmadas / reclasificadas / descartadas")[1].splitlines()[0],
          "revisado: conteo de reclasificadas y descartadas")
resumen_r = {f[0]: f for f in filas(r4, r"\| (C|N|O|M|SE|NA) ")}
comprobar(sum(int(f[-1]) for f in resumen_r.values()) == len(lista), "revisado: el resumen sigue sumando todo")
comprobar(f"{desc}: Descartado (nota de prueba)" in r3, "revisado: A3 registra la decisión en «Revisión humana»")
comprobar(desc not in r5, "revisado: A5 no registra el hallazgo descartado")

# ---------- el agente no lee la clave ----------
fuente = (RAIZ / "agente" / "formularios_pims.py").read_text(encoding="utf-8")
comprobar("clave" not in fuente.lower().replace("clave de", ""), "formularios_pims no lee la clave de la simulación")

shutil.rmtree(tmp, ignore_errors=True)
print(f"OK {ok} · FALLAS {fallas}")
sys.exit(1 if fallas else 0)
