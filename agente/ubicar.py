"""Ubica las citas de evidencia en los documentos: documento, versión, sección y fragmento (sin IA).

Sirve para responder «¿qué documento lo respalda y en qué parte aparece?» con un dato comprobado, no con la memoria
del modelo. Los documentos SIM-PIMS son Markdown sin páginas: la ubicación es la sección (§). En los PDF de varias
páginas, evidencias.cargar inserta «[página N]» y aquí se informa la página.
"""

import re
from difflib import SequenceMatcher

from agente import verificar

# "texto" [SIM-PIMS-05 §6]  ·  «texto» [CODIGO]
RE_CITA = re.compile(r'["“«]([^"”»]{8,}?)["”»]\s*\[([A-Za-z0-9._-]+)\s*(§[^\]]*)?\]')
RE_SIN_CITA = re.compile(r"\bFalta\s*\[([A-Za-z0-9._-]+)\s*(§[^\]]*)?\]")
RE_VERSION = re.compile(r"^\|\s*Versión\s*\|\s*([^|]+?)\s*\|", re.M)
RE_PAGINA = re.compile(r"^\[página (\d+)\]$")
ANONIMO = "persona simulada"  # el agente reemplaza los nombres por cargos: esa celda no se puede comparar


def citas(texto: str) -> list[dict]:
    """Citas («texto» [código §sección]) y faltas declaradas («Falta [código §sección]») de un texto."""
    out = [{"cita": m.group(1).strip(), "codigo": m.group(2), "seccion_declarada": (m.group(3) or "").strip()}
           for m in RE_CITA.finditer(texto or "")]
    out += [{"cita": "", "codigo": m.group(1), "seccion_declarada": (m.group(2) or "").strip()}
            for m in RE_SIN_CITA.finditer(texto or "")]
    return out


def _partes(cita: str) -> list[str]:
    trozos = []
    for p in re.split(verificar.RE_ELISION, verificar.sin_eco_de_referencia(cita)):
        trozos += [t for t in p.split("|") if ANONIMO not in t]  # celdas de tabla; se omiten las anonimizadas
    return [n for n in (verificar.norm(t) for t in trozos) if len(n) >= 6]


def _bloques(texto: str):
    """(sección, página, bloque) por párrafo o fila; la sección es el último encabezado ## visto."""
    seccion, pagina, buf = "", None, []
    for linea in texto.splitlines() + [""]:
        m = RE_PAGINA.match(linea.strip())
        if m:
            pagina = int(m.group(1))
            continue
        if linea.startswith("#"):
            if buf:
                yield seccion, pagina, "\n".join(buf)
                buf = []
            if linea.startswith("##"):
                seccion = linea.lstrip("#").strip()
            continue
        if not linea.strip() or linea.startswith("|"):
            if buf:
                yield seccion, pagina, "\n".join(buf)
                buf = []
            if linea.startswith("|"):
                yield seccion, pagina, linea
            continue
        buf.append(linea)


def ubicar(cita: str, codigo: str, docs: list[dict], pruebas: dict[str, dict] | None = None) -> dict:
    """docs: los de evidencias.cargar (codigo, archivo, texto); pruebas: filas de pruebas_registros.csv por código.
    Devuelve estado, documento, versión, sección, página y fragmento. Estados: literal · en otro documento ·
    aproximada · no encontrada · falta declarada · prueba sobre registros · documento inexistente."""
    por_codigo = {d["codigo"]: d for d in docs}
    base = {"codigo_citado": codigo, "documento": codigo if codigo in por_codigo else "", "version": "",
            "archivo": "", "seccion": "", "pagina": None, "fragmento": ""}
    if pruebas and codigo in pruebas:  # evidencia de la BD (RG-01…), no de un documento
        r = pruebas[codigo]
        return dict(base, estado="prueba sobre registros", documento=codigo, seccion=r.get("Tabla de la BD", ""),
                    fragmento=f"{r.get('Prueba', '')}. Población: {r.get('Población', '')} "
                              f"Excepciones: {r.get('Excepciones', '—')}. Resultado: {r.get('Resultado', '')}")
    if not cita:
        return dict(base, estado="falta declarada" if codigo in por_codigo else "documento inexistente")
    partes = _partes(cita)
    if not partes:
        return dict(base, estado="no comprobable")
    normas = {c: verificar.norm(d["texto"]) for c, d in por_codigo.items()}
    donde = [c for c, t in normas.items() if all(p in t for p in partes)]
    if not donde and codigo in por_codigo and verificar._aproximada(partes, normas[codigo]):
        d = por_codigo[codigo]  # casi literal (palabra cambiada u omitida): se ubica el bloque más parecido
        v = RE_VERSION.search(d["texto"])
        pw = " ".join(partes).split()

        def cubre(b):  # proporción de las palabras de la cita que aparecen, en orden, en el bloque
            return sum(x.size for x in SequenceMatcher(None, pw, verificar.norm(b[2]).split(),
                                                       autojunk=False).get_matching_blocks()) / len(pw)
        mejor = max(_bloques(d["texto"]), key=cubre, default=("", None, ""))
        return dict(base, estado="aproximada", version=v.group(1).strip() if v else "", archivo=d["archivo"],
                    seccion=mejor[0], pagina=mejor[1], fragmento=mejor[2].strip()[:700])
    if not donde:
        return dict(base, estado="no encontrada" if codigo in por_codigo else "documento inexistente")
    cod = codigo if codigo in donde else donde[0]
    d = por_codigo[cod]
    v = RE_VERSION.search(d["texto"])
    out = dict(base, estado="literal" if cod == codigo else "en otro documento", documento=cod,
               version=v.group(1).strip() if v else "", archivo=d["archivo"])
    for seccion, pagina, bloque in _bloques(d["texto"]):
        nb = verificar.norm(bloque)
        if all(p in nb for p in partes) or partes[0] in nb:
            out.update(seccion=seccion, pagina=pagina, fragmento=bloque.strip()[:700])
            break
    return out


def etiqueta(u: dict) -> str:
    """«SIM-PIMS-05 v3.1 · §6. Riesgo residual» (y la página si la hay)."""
    if u["estado"] == "prueba sobre registros":
        return f"{u['documento']} · BD-PIMS-UNSA ({u['seccion']})"
    t = u["documento"] + (f" v{u['version']}" if u["version"] else "")
    if u.get("pagina"):
        t += f" · página {u['pagina']}"
    if u["seccion"]:
        t += f" · § {u['seccion']}"
    return t
