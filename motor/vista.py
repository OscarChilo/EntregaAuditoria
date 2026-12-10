"""Lectura del informe de SK-01 (informe.md) para mostrarlo en la interfaz, sin IA.

secciones(texto) → {"aviso", "resumen", "datos", "matriz", "titular", "recorrido", "limitaciones"}
tabla(md)        → filas de la primera tabla Markdown como diccionarios
estados(resumen) → {estado: n.° de controles} de la tabla «Estado | Filas | IDs» del resumen
"""

import re

_MARCAS = [("matriz", r"^## 2\. "), ("titular", r"^## 3\. "), ("recorrido", r"^## 4\. "), ("limitaciones", r"^## 6\. ")]


def secciones(texto: str) -> dict[str, str]:
    out = {k: "" for k in ("aviso", "resumen", "datos", "matriz", "titular", "recorrido", "limitaciones")}
    i_res = re.search(r"^## Resumen generado por la aplicación", texto, re.M)
    i_eval = re.search(r"^# Evaluación SK-01", texto, re.M)
    if not i_eval:  # formato desconocido: todo como datos
        out["datos"] = texto
        return out
    out["aviso"] = texto[:i_res.start() if i_res else i_eval.start()].strip()
    if i_res:
        out["resumen"] = texto[i_res.end():i_eval.start()].strip().rstrip("-").strip()
    cuerpo = texto[i_eval.start():]
    cortes = [(k, m.start()) for k, p in _MARCAS if (m := re.search(p, cuerpo, re.M))]
    cortes.sort(key=lambda x: x[1])
    out["datos"] = cuerpo[:cortes[0][1]].strip() if cortes else cuerpo.strip()
    for n, (k, ini) in enumerate(cortes):
        fin = cortes[n + 1][1] if n + 1 < len(cortes) else len(cuerpo)
        out[k] = re.sub(r"^## \d+\. [^\n]*\n", "", cuerpo[ini:fin].strip(), count=1).strip()
    return out


def _celdas(linea: str) -> list[str]:
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def tabla(md: str) -> list[dict]:
    """Filas de la primera tabla Markdown de md (las celdas con «|» de más se unen a la última columna)."""
    lineas = [l for l in md.splitlines() if l.strip().startswith("|")]
    if len(lineas) < 2:
        return []
    cab = _celdas(lineas[0])
    filas = []
    for l in lineas[2:]:
        c = _celdas(l)
        if len(c) > len(cab):
            c = c[:len(cab) - 1] + [" | ".join(c[len(cab) - 1:])]
        filas.append(dict(zip(cab, c + [""] * (len(cab) - len(c)))))
    return filas


def estados(resumen: str) -> dict[str, int]:
    m = re.search(r"^\| Estado \| Filas \| IDs \|.*?(?=\n\n|\Z)", resumen, re.M | re.S)
    if not m:
        return {}
    out = {}
    for f in tabla(m.group(0)):
        try:
            out[f["Estado"]] = int(f["IDs"])
        except (KeyError, ValueError):
            pass
    return out


def sin_tabla_estados(resumen: str) -> str:
    return re.sub(r"^\| Estado \| Filas \| IDs \|.*?(?=\n\n|\Z)", "", resumen, flags=re.M | re.S).strip()
