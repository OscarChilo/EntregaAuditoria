"""Medición consolidada de varias ejecuciones del agente contra la clave (paso F). Sin red y sin IA.

Lee de cada ejecución lista_verificacion.csv, seguimiento.csv y metadatos.json, y de simulacion/clave/ la clave de
vacíos (clave_simulacion.md) y la del historial (clave_historial_2019-2026.md: seguimiento esperado y regresiones).
Es una herramienta del equipo, no del agente: el agente nunca lee la clave.

Uso: python agente/medir_varias.py resultados_agente/ejecucion14_* resultados_agente/ejecucion15_* ... --salida docs/medicion_paso_F.md
"""

import argparse
import csv
import glob
import json
import re
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from agente.medir import RE_ID, leer_clave  # noqa: E402

DIR_CLAVE = RAIZ / "simulacion" / "clave"
EN_REGISTROS = {"S-15", "S-16"}  # vacíos que el agente v0.7 ve en las pruebas sobre registros (RG-01, RG-03)


def _celdas(linea: str) -> list[str]:
    return [x.strip() for x in linea.strip().strip("|").split("|")]


def leer_historial(ruta: Path) -> tuple[dict[str, str], list[str]]:
    """(seguimiento esperado {HAL: etiqueta}, vacíos que son regresión)."""
    seg, regr, sec = {}, [], ""
    for l in ruta.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            sec = l
        elif l.startswith("|") and "Seguimiento esperado" in sec:
            c = _celdas(l)
            if re.fullmatch(r"HAL-\d{4}-\w+", c[0]):
                seg[c[0]] = c[1].strip("[]")
        elif l.startswith("|") and "Regresiones" in sec:
            c = _celdas(l)
            if re.fullmatch(r"S-\d+", c[0]):
                regr.append(c[0])
    return seg, regr


def _csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def medir_una(carpeta: Path, sembrados, aceptables, seg_esp) -> dict:
    res = {r["Código de requisito"]: r for r in _csv(carpeta / "lista_verificacion.csv")}
    meta = json.loads((carpeta / "metadatos.json").read_text(encoding="utf-8"))
    por_vacio = {}
    for s in sembrados:
        obt = res.get(s["req"], {}).get("Resultado propuesto", "(sin fila)")
        por_vacio[s["id"]] = {"obtenido": obt, "detectado": obt in (s["esperado"], s["aceptable"]),
                              "exacto": obt == s["esperado"]}
    reqs = {s["req"] for s in sembrados}
    fp = {i: r["Resultado propuesto"] for i, r in res.items()
          if r["Resultado propuesto"] in ("N", "O") and i not in reqs and i not in aceptables}
    seg = {r["Hallazgo"]: r["Resultado"].strip("[]") for r in _csv(carpeta / "seguimiento.csv")}
    uso = [l.get("uso") or {} for l in meta["llamadas"]]
    return {"nombre": carpeta.name, "vacios": por_vacio, "fp": fp,
            "seguimiento": {h: (seg.get(h, "—"), seg.get(h) == e) for h, e in seg_esp.items()},
            "reabre": meta.get("hallazgos_reabren", {}), "llamadas": len(meta["llamadas"]),
            "tokens_entrada": sum(u.get("entrada") or 0 for u in uso),
            "reanudada": any(l.get("reutilizada") for l in meta["llamadas"]),
            "modelo": meta.get("modelo"), "agente": meta.get("agente_version"),
            "conteos": meta.get("conteos", {}), "citas": _citas(carpeta)}


def _citas(carpeta: Path) -> dict[str, int]:
    v = carpeta / "verificacion.md"
    if not v.exists():
        return {}
    m = re.search(r"## Citas de SK-02\s+(.+)", v.read_text(encoding="utf-8"))
    return {k.strip(): int(n) for k, n in re.findall(r"([^,:]+):\s*(\d+)", m.group(1))} if m else {}


def _resumen(valores: list[float]) -> str:
    if not valores:
        return "—"
    media = statistics.mean(valores)
    return f"{media:.1f} (mín. {min(valores):g}, máx. {max(valores):g})" if len(valores) > 1 else f"{media:g}"


def informe(medidas: list[dict], sembrados, seg_esp, regresiones) -> str:
    n = len(medidas)
    ids = [s["id"] for s in sembrados]
    det = [sum(m["vacios"][i]["detectado"] for i in ids) for m in medidas]
    exa = [sum(m["vacios"][i]["exacto"] for i in ids) for m in medidas]
    fps = [len(m["fp"]) for m in medidas]
    segok = [sum(ok for _, ok in m["seguimiento"].values()) for m in medidas]
    grupos = {"En documentos (no regresión)": [i for i in ids if i not in regresiones and i not in EN_REGISTROS],
              "En documentos (regresión de la v3.1)": [i for i in ids if i in regresiones],
              "En registros de la BD (pruebas RG)": [i for i in ids if i in EN_REGISTROS]}
    l = ["# Medición del paso F — agente de auditoría", "",
         "> **Sesgo declarado:** la misma IA redactó los documentos sintéticos, la clave y las skills; las pruebas sobre "
         "registros listan excepciones ya calculadas; la comparación entre versiones facilita las regresiones. Las cifras "
         "miden la detección de vacíos sembrados, no la calidad de una auditoría real.", "",
         f"Ejecuciones: {n} · modelo `{medidas[0]['modelo']}` · agente v{medidas[0]['agente']} · auditoría AUD-2026-001 · "
         f"clave de {len(ids)} vacíos y {len(seg_esp)} hallazgos de seguimiento.", "",
         "## 1. Resultado global", "", "| Métrica | Media (rango) |", "|---|---|",
         f"| Vacíos detectados (clasificación esperada o aceptable), de {len(ids)} | {_resumen(det)} |",
         f"| Clasificación exacta, de {len(ids)} | {_resumen(exa)} |",
         f"| Posibles falsos positivos (N u O fuera de la clave) | {_resumen(fps)} |",
         f"| Seguimiento con el resultado esperado, de {len(seg_esp)} | {_resumen(segok)} |",
         f"| Llamadas al modelo | {_resumen([m['llamadas'] for m in medidas])} |",
         f"| Tokens de entrada reales por ejecución (miles; sin las reanudadas) | "
         f"{_resumen([round(m['tokens_entrada'] / 1000) for m in medidas if not m['reanudada']])} |", ""]
    l += ["| Ejecución | Detectados | Exactos | Posibles FP | Seguimiento | Citas no literales |", "|---|---|---|---|---|---|"]
    l += [f"| {m['nombre']} | {d} | {e} | {f} | {s} | {m['citas'].get('no literal', '—')} de "
          f"{sum(m['citas'].values()) or '—'} |" for m, d, e, f, s in zip(medidas, det, exa, fps, segok)]
    l += ["", "## 2. Por tipo de vacío", "", "| Grupo | Vacíos | Detección media |", "|---|---|---|"]
    for g, gi in grupos.items():
        if gi:
            tasa = statistics.mean(sum(m["vacios"][i]["detectado"] for i in gi) / len(gi) for m in medidas)
            l.append(f"| {g} | {', '.join(gi)} | {100 * tasa:.0f} % |")
    l += ["", "## 3. Por vacío", "", "| Vacío | Requisito | Esperado | " + " | ".join(f"E{k + 1}" for k in range(n))
          + " | Detectado en |", "|---|---|---|" + "---|" * n + "---|"]
    for s in sembrados:
        obt = [m["vacios"][s["id"]]["obtenido"] for m in medidas]
        k = sum(m["vacios"][s["id"]]["detectado"] for m in medidas)
        l.append(f"| {s['id']} | {s['req']} | {s['esperado']}{' (o ' + s['aceptable'] + ')' if s['aceptable'] else ''} | "
                 + " | ".join(obt) + f" | {k} de {n} |")
    l += ["", "## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)", "",
          "| Hallazgo | Esperado | " + " | ".join(f"E{k + 1}" for k in range(n)) + " | Acierto |", "|---|---|" + "---|" * n + "---|"]
    for h, e in seg_esp.items():
        l.append(f"| {h} | {e} | " + " | ".join(m["seguimiento"][h][0] for m in medidas)
                 + f" | {sum(m['seguimiento'][h][1] for m in medidas)} de {n} |")
    reab = [sum(h in m["reabre"].values() for h in ("HAL-2025-002", "HAL-2025-003")) for m in medidas]
    l += ["", f"Reaperturas esperadas (HAL-2025-002 y HAL-2025-003 con un hallazgo nuevo «reabre»): {_resumen(reab)} de 2.", ""]
    todos = {}
    for m in medidas:
        for i, c in m["fp"].items():
            todos.setdefault(i, []).append(c)
    estables = sorted((i for i, v in todos.items() if len(v) == n), key=lambda i: [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in i.split(".")])
    l += ["## 5. Posibles falsos positivos", "",
          f"Distintos en total: {len(todos)}. **Presentes en las {n} ejecuciones ({len(estables)}):** "
          f"{', '.join(estables) or 'ninguno'}. Los que aparecen en una sola ejecución son sobre todo variación del modelo.", "",
          "| Requisito | Ejecuciones en que aparece | Clasificaciones |", "|---|---|---|"]
    l += [f"| {i} | {len(v)} de {n} | {', '.join(v)} |" for i, v in sorted(todos.items(), key=lambda x: (-len(x[1]), x[0]))]
    l += ["", "## 6. Uso del modelo", "",
          "La estimación del agente (caracteres ÷ 4) queda por debajo de lo que cuenta Google (≈ 1,3 veces más, según "
          "`metadatos.json`): por eso el tope del agente es 150 000 tokens estimados por minuto (con 200 000 hubo un "
          "error 429). Las ejecuciones reanudadas solo registran los tokens de las llamadas nuevas.", ""]
    return "\n".join(l)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("carpetas", nargs="+")
    ap.add_argument("--salida", default=str(RAIZ / "docs" / "medicion_paso_F.md"))
    a = ap.parse_args()
    sembrados, aceptables = leer_clave(DIR_CLAVE / "clave_simulacion.md")
    seg_esp, regresiones = leer_historial(DIR_CLAVE / "clave_historial_2019-2026.md")
    # PowerShell no expande comodines: se expanden aquí
    carpetas = [x for c in a.carpetas for x in (sorted(glob.glob(c)) or [c])]
    medidas = [medir_una(Path(c), sembrados, aceptables, seg_esp) for c in carpetas]
    Path(a.salida).write_text(informe(medidas, sembrados, seg_esp, regresiones), encoding="utf-8")
    det = [sum(v["detectado"] for v in m["vacios"].values()) for m in medidas]
    print(f"{len(medidas)} ejecuciones · detectados {_resumen(det)} de {len(sembrados)} — {a.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
