"""Revisión del equipo auditor sobre los hallazgos propuestos por el agente (interfaz v0.9).

Dos archivos en la carpeta de cada ejecución; las propuestas del agente (hallazgos.csv) nunca se modifican:

- revision_equipo.csv: decisión vigente por hallazgo. Lo leen la app y formularios_pims (versión revisada).
  Se reescribe al guardar; las filas sin cambios conservan su revisor y su fecha.
- revision_equipo_historial.csv: una fila por cada decisión registrada (anterior → nueva, motivo, revisor y fecha).
  Solo se agregan filas: así queda la trazabilidad de quién cambió qué y por qué (ISO 19011:2026 6.4.9 y 6.5;
  FOR-PIMS-10 §6.8).

Reclasificar o descartar exige un motivo: el auditor que firma el informe debe poder ver por qué el equipo se apartó
de la propuesta.
"""

import csv
from datetime import datetime
from pathlib import Path

OPCIONES = ["Pendiente", "Confirmado", "Reclasificado a N", "Reclasificado a O", "Reclasificado a M", "Descartado"]
EXIGEN_MOTIVO = {"Reclasificado a N", "Reclasificado a O", "Reclasificado a M", "Descartado"}
ARCH_VIGENTE = "revision_equipo.csv"
ARCH_HISTORIAL = "revision_equipo_historial.csv"
CAMPOS = ["N.°", "Clasificación", "Revisión del equipo", "Nota", "Revisor", "Fecha"]
CAMPOS_HIST = ["Fecha", "Revisor", "N.°", "Clasificación propuesta", "Decisión anterior", "Decisión", "Motivo"]


def _leer(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def vigente(carpeta: Path) -> dict[str, dict]:
    """Decisión vigente por N.° de hallazgo."""
    return {r["N.°"]: r for r in _leer(carpeta / ARCH_VIGENTE)}


def historial(carpeta: Path, hallazgo: str | None = None) -> list[dict]:
    """Decisiones registradas, de la más reciente a la más antigua."""
    filas = [r for r in _leer(carpeta / ARCH_HISTORIAL) if hallazgo is None or r["N.°"] == hallazgo]
    return list(reversed(filas))


def faltan_motivo(filas: list[dict]) -> list[str]:
    return [f["N.°"] for f in filas if f.get("Revisión del equipo") in EXIGEN_MOTIVO and not str(f.get("Nota") or "").strip()]


def guardar(carpeta: Path, filas: list[dict], revisor: str, ahora: datetime | None = None) -> dict:
    """Registra la revisión. `filas`: N.°, Clasificación, Revisión del equipo, Nota (una por hallazgo).

    Devuelve {"cambios": n, "faltan_motivo": [...]}. Si falta algún motivo no escribe nada.
    """
    revisor = revisor.strip()
    if not revisor:
        raise ValueError("Falta el nombre de quien revisa.")
    faltan = faltan_motivo(filas)
    if faltan:
        return {"cambios": 0, "faltan_motivo": faltan}
    fecha = (ahora or datetime.now()).isoformat(timespec="minutes")
    previa = vigente(carpeta)
    nuevas, cambios = [], []
    for f in filas:
        dec = f.get("Revisión del equipo") or "Pendiente"
        if dec not in OPCIONES:
            raise ValueError(f"Decisión no válida para {f['N.°']}: {dec}")
        nota = str(f.get("Nota") or "").strip()
        ant = previa.get(f["N.°"], {})
        dec_ant, nota_ant = ant.get("Revisión del equipo") or "Pendiente", (ant.get("Nota") or "").strip()
        if (dec, nota) != (dec_ant, nota_ant):
            cambios.append({"Fecha": fecha, "Revisor": revisor, "N.°": f["N.°"],
                            "Clasificación propuesta": f["Clasificación"], "Decisión anterior": dec_ant,
                            "Decisión": dec, "Motivo": nota})
            nuevas.append({"N.°": f["N.°"], "Clasificación": f["Clasificación"], "Revisión del equipo": dec,
                           "Nota": nota, "Revisor": revisor, "Fecha": fecha})
        else:
            nuevas.append({"N.°": f["N.°"], "Clasificación": f["Clasificación"], "Revisión del equipo": dec,
                           "Nota": nota, "Revisor": ant.get("Revisor", ""), "Fecha": ant.get("Fecha", "")})
    if not cambios:
        return {"cambios": 0, "faltan_motivo": []}
    with (carpeta / ARCH_VIGENTE).open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(nuevas)
    ruta_h = carpeta / ARCH_HISTORIAL
    nuevo = not ruta_h.exists()
    with ruta_h.open("a", encoding="utf-8-sig" if nuevo else "utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS_HIST)
        if nuevo:
            w.writeheader()
        w.writerows(cambios)
    return {"cambios": len(cambios), "faltan_motivo": []}


def resumen(carpeta: Path, n_hallazgos: int) -> dict[str, int]:
    """Conteo por decisión (los hallazgos sin fila cuentan como Pendiente)."""
    cuenta = {o: 0 for o in OPCIONES}
    v = vigente(carpeta)
    for r in v.values():
        cuenta[r.get("Revisión del equipo") or "Pendiente"] = cuenta.get(r.get("Revisión del equipo") or "Pendiente", 0) + 1
    cuenta["Pendiente"] += max(0, n_hallazgos - len(v))
    return cuenta
