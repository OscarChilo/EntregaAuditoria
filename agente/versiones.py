"""Comparación de cada documento de evidencia con su versión anterior (paso E).

ISO 19011:2026 6.3.1 pide revisar la información documentada pertinente, y ISO/IEC 27701:2025 7.5.2 exige que los
cambios se identifiquen y revisen. Comparar versiones permite detectar **regresiones**: requisitos que la versión
anterior cumplía y la vigente perdió.

La comparación es determinista (difflib): no usa el modelo. Sus resultados:
- comparacion_versiones.md, para el equipo auditor;
- un bloque de contexto para SK-02 con el texto de la versión anterior que ya no está en la vigente. Ese texto
  **no es evidencia vigente**: el verificador de citas solo acepta citas de los documentos vigentes.
"""

import difflib
import re
from pathlib import Path

from agente.bd import BD, version_corta

RAIZ = Path(__file__).resolve().parent.parent
MAX_POR_DOC = 1800  # caracteres del bloque de contexto por documento


def _lineas(texto: str) -> list[str]:
    """Líneas de contenido: sin el encabezado (antes de la primera sección «## »), sin el historial de cambios,
    sin separadores de tabla ni líneas vacías."""
    out, cuerpo = [], False
    for l in texto.splitlines():
        s = l.strip()
        if s.startswith("## "):
            cuerpo = not re.search(r"historial de cambios", s, re.I)
            if cuerpo:
                out.append(s)
            continue
        if cuerpo and s and not re.fullmatch(r"\|?[\s|:-]+\|?", s):
            out.append(s)
    return out


def comparar_textos(anterior: str, vigente: str) -> dict:
    a, v = _lineas(anterior), _lineas(vigente)
    eliminadas, agregadas, modificadas = [], [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, v, autojunk=False).get_opcodes():
        if op == "delete":
            eliminadas += a[i1:i2]
        elif op == "insert":
            agregadas += v[j1:j2]
        elif op == "replace":
            viejas, nuevas = a[i1:i2], v[j1:j2]
            usadas = set()
            for x in viejas:  # empareja cada línea vieja con la nueva más parecida
                mejor, r = None, 0.0
                for k, y in enumerate(nuevas):
                    if k not in usadas:
                        q = difflib.SequenceMatcher(None, x, y).ratio()
                        if q > r:
                            mejor, r = k, q
                if mejor is not None and r >= 0.55:
                    usadas.add(mejor)
                    modificadas.append((x, nuevas[mejor]))
                else:
                    eliminadas.append(x)
            agregadas += [y for k, y in enumerate(nuevas) if k not in usadas]
    return {"eliminadas": eliminadas, "agregadas": agregadas, "modificadas": modificadas}


def comparar(bd: BD, docs: list[dict], fecha: str) -> list[dict]:
    """Para cada documento de evidencia cuya versión vigente figura en core_documentversion, lo compara con la
    versión anterior registrada. Los documentos que no están en la BD (p. ej., subidos por el usuario) se omiten."""
    out = []
    for d in docs:
        vs = [v for v in bd.versiones(d["codigo"]) if v["fecha"] <= fecha]
        idx = next((k for k, v in enumerate(vs) if Path(v["file"]).name == d["archivo"]), None)
        if idx is None or idx == 0:
            continue
        prev, cur = vs[idx - 1], vs[idx]
        ruta = RAIZ / prev["file"]
        if not ruta.exists():
            continue
        c = comparar_textos(ruta.read_text(encoding="utf-8"), d["texto"])
        out.append({"codigo": d["codigo"], "anterior": prev["corta"], "fecha_anterior": prev["fecha"],
                    "vigente": cur["corta"], "fecha_vigente": cur["fecha"], "resumen": cur["change_summary"], **c})
    return out


def bloque(comparaciones: list[dict]) -> str:
    """Contexto para SK-02: texto de la versión anterior que ya no está, o cambió, en la vigente."""
    if not comparaciones:
        return ""
    l = ["<<<CAMBIOS RESPECTO DE LA VERSIÓN ANTERIOR (contexto; NO es evidencia vigente)>>>",
         "Texto de la versión anterior de cada documento que la versión vigente eliminó o cambió. Úsalo solo para "
         "reconocer regresiones; las citas de «Respalda» y «Contradicho» deben salir de los documentos vigentes."]
    for c in comparaciones:
        partes = [f"- Eliminado: «{x}»" for x in c["eliminadas"]] + \
                 [f"- Cambiado: «{x}» → «{y}»" for x, y in c["modificadas"]]
        texto, usados = [], 0
        for p in partes:
            if usados + len(p) > MAX_POR_DOC:
                texto.append(f"- (… {len(partes) - len(texto)} cambios más)")
                break
            texto.append(p)
            usados += len(p)
        l += ["", f"{c['codigo']} v{c['anterior']} ({c['fecha_anterior']}) → v{c['vigente']} ({c['fecha_vigente']}). "
                  f"Motivo registrado: {c['resumen']}"] + (texto or ["- Sin cambios de contenido."])
    l.append("<<<FIN DE LOS CAMBIOS>>>")
    return "\n".join(l)


def informe(comparaciones: list[dict], plan: dict) -> str:
    l = [f"# Comparación entre versiones — {plan['codigo']}", "",
         "> Comparación automática (sin IA) de cada documento de evidencia con su versión anterior registrada en "
         "`core_documentversion`. Sirve para detectar regresiones; el equipo auditor decide si cada cambio es un "
         "hallazgo.", "",
         "| Documento | Versión anterior | Versión vigente | Motivo registrado | Eliminadas | Cambiadas | Agregadas |",
         "|---|---|---|---|---|---|---|"]
    l += [f"| {c['codigo']} | {c['anterior']} ({c['fecha_anterior']}) | {c['vigente']} ({c['fecha_vigente']}) | "
          f"{c['resumen']} | {len(c['eliminadas'])} | {len(c['modificadas'])} | {len(c['agregadas'])} |"
          for c in comparaciones]
    for c in comparaciones:
        l += ["", f"## {c['codigo']} v{c['anterior']} → v{c['vigente']}", ""]
        if c["eliminadas"]:
            l += ["**Eliminado:**", ""] + [f"- {x}" for x in c["eliminadas"]] + [""]
        if c["modificadas"]:
            l += ["**Cambiado:**", ""] + [f"- {x}\n  → {y}" for x, y in c["modificadas"]] + [""]
        if c["agregadas"]:
            l += ["**Agregado:**", ""] + [f"- {x}" for x in c["agregadas"]] + [""]
        if not (c["eliminadas"] or c["modificadas"] or c["agregadas"]):
            l += ["Sin cambios de contenido.", ""]
    return "\n".join(l) + "\n"


__all__ = ["comparar", "comparar_textos", "bloque", "informe", "version_corta"]
