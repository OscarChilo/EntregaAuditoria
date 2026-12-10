"""Lectura y verificación de forma de las respuestas de SK-02, SK-03 y SK-04.

Como en la primera entrega, se comprueba la forma (cobertura, citas literales, coherencia entre
elementos y resultado), no si la conclusión es correcta: eso lo decide el equipo auditor.
"""

import json
import re
from difflib import SequenceMatcher
import unicodedata
from datetime import date, timedelta

RESULTADOS = ["Conforme", "N", "O", "M", "Sin evidencia"]
CIERRE = {"SK-02": "--- FIN SK-02 ---", "SK-03": "--- FIN SK-03 ---", "SK-04": "--- FIN SK-04 ---"}
DIAS = {"N": 60, "O": 90, "M": 120}  # plazo propuesto (metodología del equipo, formatos_salida_agente/plan_accion.md)
RE_ESTADO = re.compile(r"\b([ER]\d+)\s+(Respalda|Falta|Contradicho)\b", re.I)
RE_CITA = re.compile(r"[\"“«](.+?)[\"”»]")
RE_REF = re.compile(r"\[([A-Za-z0-9._-]+)(?:\s*§\s*([^\]]*))?\]")
PROHIBIDAS = re.compile(r"certificad|cumple (con )?la norma|es conforme con la norma|plenamente conforme", re.I)


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKC", t)
    t = t.replace("“", '"').replace("”", '"').replace("«", '"').replace("»", '"').replace("’", "'")
    t = re.sub(r"[*_`#>]", "", t)          # marcas de Markdown: se quitan sin dejar espacio
    t = re.sub(r"[|:]", " ", t)            # bordes de tabla y «Campo: valor» equivalen a un espacio
    return re.sub(r"\s+", " ", t).strip().lower()


# Separadores de fragmentos de una cita: elisiones («...», «…», «[...]», «(...)») y celdas unidas con « · »
RE_ELISION = re.compile(r"\(\s*(?:\.\.\.|…)\s*\)|\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…|\s·\s")


RE_ECO_REF = re.compile(r"^\s*\[?[A-Za-z][A-Za-z0-9._-]*-\d+\s*(?:§\s*[^|\]]*)?\]?\s*\|\s*")


def sin_eco_de_referencia(cita: str) -> str:
    """Quita la referencia que el modelo a veces repite dentro de las comillas («SIM-PIMS-08 §4 | texto»): es un eco
    de formato, no parte de la cita."""
    return RE_ECO_REF.sub("", cita, count=1)


def texto_para_citas(t: str) -> str:
    """Agente v0.7.1: el texto normalizado con y sin las viñetas o números de lista, separados por un salto que
    ninguna cita cruza: la cita vale si es literal en cualquiera de las dos formas."""
    return norm(t) + " \u241e " + norm(sin_vinetas(t))


def sin_vinetas(t: str) -> str:
    """Agente v0.7.1: quita las viñetas y números de lista al inicio de línea («- », «1. »), para que una cita que une
    elementos consecutivos de una lista se reconozca como literal."""
    return re.sub(r"(?m)^[ \t]*(?:[-*+]|\d+[.)])[ \t]+", "", t)


def celdas(linea: str) -> list[str]:
    return [x.strip() for x in linea.strip().strip("|").split("|")]


def filas(texto: str, primera: re.Pattern) -> list[list[str]]:
    return [celdas(l) for l in texto.splitlines() if l.lstrip().startswith("|") and primera.fullmatch(celdas(l)[0])]


def _aproximada(partes: list[str], texto: str) -> bool:
    """Cada fragmento coincide casi palabra por palabra con un pasaje del documento: al menos el 85 % de sus
    palabras, en orden, dentro de un tramo corto, y con un bloque continuo de al menos la mitad del fragmento.
    Distingue una cita levemente parafraseada (palabra cambiada, conector omitido) de una cita inventada."""
    tw = texto.split()
    for p in partes:
        pw = p.split()
        if len(pw) < 4:
            if p not in texto:
                return False
            continue
        bloques = [b for b in SequenceMatcher(None, pw, tw, autojunk=False).get_matching_blocks() if b.size]
        if not bloques:
            return False
        cubiertas, mayor = sum(b.size for b in bloques), max(b.size for b in bloques)
        tramo = bloques[-1].b + bloques[-1].size - bloques[0].b
        if cubiertas / len(pw) < 0.85 or mayor / len(pw) < 0.5 or tramo > 2 * len(pw) + 10:
            return False
    return True


def clasificar_cita(cita: str, codigo: str | None, docs: dict[str, str], tolerancia: bool = False) -> str:
    """literal · literal en otro documento · aproximada (solo con tolerancia) · no literal · documento inexistente."""
    # «...», «…» y « · » separan fragmentos (p. ej., celdas de una tabla); cada fragmento debe ser literal
    partes = [norm(p) for p in re.split(RE_ELISION, sin_eco_de_referencia(cita)) if norm(p)]
    en = lambda t: all(p in t for p in partes)  # noqa: E731
    if codigo and codigo in docs and en(docs[codigo]):
        return "literal"
    if any(en(t) for t in docs.values()):
        return "literal en otro documento"
    if codigo and codigo not in docs:
        return "documento inexistente"
    if tolerancia and codigo in docs and _aproximada(partes, docs[codigo]):
        return "aproximada"
    return "no literal"



def documentos_con_cita(cita: str, docs: dict[str, str]) -> list[str]:
    """Códigos de los documentos donde la cita es literal (para indicar dónde está realmente)."""
    partes = [norm(p) for p in re.split(RE_ELISION, sin_eco_de_referencia(cita)) if norm(p)]
    return [c for c, t in docs.items() if partes and all(p in t for p in partes)]

# ---------------------------------------------------------------------------------------------------------------
# Citas débiles (agente v0.7.1): literales, pero no demuestran el elemento (criterios.md §2)
# ---------------------------------------------------------------------------------------------------------------
RE_SEC_PROPOSITO = re.compile(r"^(?:\d+(?:\.\d+)*\.?\s*)?(prop[oó]sito|objetivo|objeto|finalidad)(?: del documento)?\s*$", re.I)
RE_SEC_HISTORIAL = re.compile(r"historial", re.I)
RE_SEPARADOR = re.compile(r"^\|?\s*:?-{3,}")


def estructura(textos_crudos: dict[str, str]) -> dict[str, dict]:
    """Por documento: encabezados (títulos y filas de cabecera de las tablas) y secciones con su tipo
    (propósito, historial o cuerpo), normalizados con norm()."""
    out = {}
    for cod, texto in textos_crudos.items():
        lineas = texto.splitlines()
        encab, secciones, tipo, buf = set(), [], "cuerpo", []
        for i, l in enumerate(lineas):
            s = l.strip()
            if s.startswith("#"):
                secciones.append((tipo, norm("\n".join(buf))))
                buf, h = [], s.lstrip("#").strip()
                encab.add(norm(h))
                tipo = "proposito" if RE_SEC_PROPOSITO.match(h) else "historial" if RE_SEC_HISTORIAL.search(h) else "cuerpo"
                continue
            if s.startswith("|") and i + 1 < len(lineas) and RE_SEPARADOR.match(lineas[i + 1].strip()):
                encab.add(norm(s))
            buf.append(l)
        secciones.append((tipo, norm("\n".join(buf))))
        out[cod] = {"encabezados": {h for h in encab if h}, "secciones": secciones}
    return out


def motivo_debil(cita: str, codigo: str | None, est: dict[str, dict], accion: str | None = None) -> str:
    """Por qué una cita literal no demuestra el elemento; «» si es una cita de contenido."""
    partes = [norm(p) for p in re.split(RE_ELISION, sin_eco_de_referencia(cita)) if norm(p)]
    if not partes:
        return ""
    if sum(len(p.split()) for p in partes) < 3:
        return "una cita de menos de 3 palabras, sin el contexto de su fila"
    if accion:
        a = norm(accion)
        if any(len(p.split()) >= 5 and (p in a or a in p) for p in partes):
            return "el texto de la acción comprometida, no su implementación"
    e = est.get(codigo or "")
    if not e:
        return ""
    if all(any(p in h for h in e["encabezados"]) for p in partes):
        return "un encabezado de tabla o un título de sección, no su contenido"
    tipos = {t for t, txt in e["secciones"] if all(p in txt for p in partes)}
    if tipos and tipos <= {"proposito"}:
        return "el propósito del documento, que anuncia y no demuestra"
    if tipos and tipos <= {"historial"}:
        return "el historial de cambios, que declara el cambio y no lo demuestra"
    return ""


def elementos_de_celda(celda: str) -> list[dict]:
    marcas = list(RE_ESTADO.finditer(celda))
    out = []
    for n, m in enumerate(marcas):
        resto = celda[m.end():marcas[n + 1].start() if n + 1 < len(marcas) else len(celda)]
        cita = RE_CITA.search(resto)
        ref = RE_REF.search(resto)
        out.append({"codigo": m.group(1).upper(), "estado": m.group(2).capitalize(),
                    "cita": cita.group(1) if cita else None, "doc": ref.group(1) if ref else None,
                    "seccion": (ref.group(2) or "").strip() if ref else ""})
    return out


def _obs(lista, paso, regla, detalle):
    lista.append({"paso": paso, "regla": regla, "detalle": detalle})


def sk02(texto: str, finish: str | None, lote: list[dict], docs: dict[str, str], paso: str,
         tolerancia: bool = False, est: dict[str, dict] | None = None, reconstruir: bool = False) -> dict:
    """est (agente v0.7.1): estructura de los documentos para detectar citas débiles; None = sin esa revisión.
    reconstruir (agente v0.7.2): el resultado es la primera celda válida desde la 4.ª columna (citas con «|»)."""
    obs, citas = [], []
    if finish != "STOP" or CIERRE["SK-02"] not in texto:
        _obs(obs, paso, "truncamiento", f"Motivo de fin {finish}; bloque de cierre {'presente' if CIERRE['SK-02'] in texto else 'ausente'}")
    esperados = {r["id"]: r for r in lote}
    rx = re.compile("|".join(re.escape(i) for i in esperados))
    vistas, resultados = {}, []
    for c in filas(texto, rx):
        k = next((k for k in range(3, len(c)) if c[k].strip() in RESULTADOS), None)
        if reconstruir and k is not None and k > 3:  # v0.7.2: «|» dentro de las citas, con o sin columna de hallazgo
            _obs(obs, paso, "formato", f"{c[0]}: carácter «|» dentro de los elementos; se reconstruye la fila")
            resto = c[k + 1:]
            evid = resto[0] if resto else ""
            hall = " | ".join(resto[1:]) if len(resto) > 1 else (evid if c[k].strip() in ("N", "O", "M") else "—")
            c = [c[0], c[1], " | ".join(c[2:k]), c[k], evid, hall]
        if len(c) == 5 and c[3].strip() in RESULTADOS:  # falta una celda: la última trae la evidencia y el hallazgo
            _obs(obs, paso, "formato", f"{c[0]}: la fila tiene 5 columnas; la última se usa como evidencia y como hallazgo")
            c = c + [c[4] if c[3].strip() in ("N", "O", "M") else "—"]
        if len(c) < 6:
            _obs(obs, paso, "formato", f"{c[0]}: la fila tiene {len(c)} columnas en lugar de 6")
            continue
        if len(c) > 6:  # «|» dentro de una cita: las tres últimas columnas siguen siendo resultado, evidencia y hallazgo
            _obs(obs, paso, "formato", f"{c[0]}: carácter «|» dentro de las celdas ({len(c)} columnas); se reconstruye la fila")
            c = [c[0], c[1], " | ".join(c[2:-3]), c[-3], c[-2], c[-1]]
        if c[0] in vistas:
            _obs(obs, paso, "cobertura", f"{c[0]}: fila repetida")
            continue
        vistas[c[0]] = True
        req, res = esperados[c[0]], c[3].strip()
        els = elementos_de_celda(c[2])
        fila = {"id": c[0], "requisito": req["requisito"], "proceso": req["proceso"], "elementos_texto": c[2],
                "elementos": els, "resultado": res, "evidencia": c[4], "hallazgo": c[5], "alertas": [],
                "id_r": req.get("id_r", "—")}
        resultados.append(fila)
        if res not in RESULTADOS:
            _obs(obs, paso, "resultado", f"{c[0]}: resultado no permitido «{res}»")
        codigos = [e["codigo"] for e in els]
        faltan = [e["codigo"] for e in req["elementos"] if e["codigo"] not in codigos]
        if faltan:
            _obs(obs, paso, "elementos", f"{c[0]}: no recorre {', '.join(faltan)}")
        rec = {e["codigo"] for e in req["elementos"] if e["recomendacion"]}
        oblig = [e for e in els if e["codigo"] not in rec]
        respalda = any(e["estado"] == "Respalda" for e in els)
        contradicho = any(e["estado"] == "Contradicho" for e in oblig)
        falta_lugar = any(e["estado"] == "Falta" and e["doc"] for e in oblig)
        falta = any(e["estado"] == "Falta" for e in oblig)
        coherente = {"Conforme": not falta and not contradicho and bool(els),
                     "N": contradicho or falta_lugar,
                     "O": respalda,
                     "M": respalda and not contradicho,
                     "Sin evidencia": not respalda and not contradicho and not falta_lugar}.get(res, True)
        if not coherente:
            _obs(obs, paso, "coherencia", f"{c[0]}: «{res}» no es coherente con sus elementos ({c[2][:120]})")
        if res in ("N", "O", "M") and c[5].strip() in ("", "—", "-"):
            _obs(obs, paso, "hallazgo", f"{c[0]}: resultado {res} sin hallazgo propuesto")
        no_literales, debiles = [], {}
        for e in els:
            if e["estado"] in ("Respalda", "Contradicho"):
                if not e["cita"]:
                    _obs(obs, paso, "citas", f"{c[0]} {e['codigo']}: {e['estado']} sin cita")
                    no_literales.append(e["codigo"])
                    continue
                cat = clasificar_cita(e["cita"], e["doc"], docs, tolerancia)
                citas.append({"id": c[0], "elemento": e["codigo"], "cita": e["cita"], "doc": e["doc"], "categoria": cat})
                if cat != "literal":
                    _obs(obs, paso, "citas", f"{c[0]} {e['codigo']}: cita {cat} «{e['cita'][:80]}»")
                    if e["estado"] == "Respalda" and cat not in ("literal en otro documento", "aproximada"):
                        no_literales.append(e["codigo"])
                if est is not None and e["estado"] == "Respalda" and e["codigo"] not in no_literales:
                    motivo = motivo_debil(e["cita"], e["doc"], est, req.get("accion"))
                    if motivo:
                        debiles[e["codigo"]] = motivo
                        _obs(obs, paso, "citas débiles", f"{c[0]} {e['codigo']}: «{e['cita'][:80]}» es {motivo}")
        # Alertas para el revisor: un resultado favorable que se apoya en citas que no están en el documento,
        # o un resultado incoherente con sus elementos, no debe aceptarse sin leer la evidencia.
        if res in ("Conforme", "M") and no_literales:
            fila["alertas"].append(f"Revisar: {res} apoyado en cita no literal ({', '.join(no_literales)})")
        if not coherente:
            fila["alertas"].append("Revisar: resultado incoherente con sus elementos")
        if res in ("Conforme", "M", "O") and debiles:
            fila["alertas"].append(f"Revisar: {res} apoyado en citas débiles ({', '.join(debiles)})")
        fila.update({"no_literales": no_literales, "coherente": coherente, "rec": rec, "debiles": debiles})
    for i in esperados:
        if i not in vistas:
            _obs(obs, paso, "cobertura", f"{i}: sin fila en la respuesta")
    return {"resultados": resultados, "observaciones": obs, "citas": citas}


def resultado_por_reglas(elementos: list[dict], rec: set[str]) -> str:
    """El resultado que corresponde a los elementos según skill/sk02/criterios.md §4."""
    oblig = [e for e in elementos if e["codigo"] not in rec]
    if any(e["estado"] == "Contradicho" for e in oblig) or any(e["estado"] == "Falta" and e["doc"] for e in oblig):
        return "N"
    if oblig and all(e["estado"] == "Respalda" for e in oblig):
        return "Conforme"
    if any(e["estado"] == "Respalda" for e in elementos):
        return "O"
    return "Sin evidencia"


def resultado_seguimiento(fila: dict) -> tuple[str, str]:
    """Agente v0.5.1, filas de seguimiento: las citas «Respalda» no verificables cuentan como «Falta» y el resultado
    se recalcula siempre con las reglas de criterios.md §4 (así un «O» con todos los elementos en «Falta» pasa a N)."""
    els = [dict(e, estado="Falta") if e["codigo"] in fila.get("no_literales", []) and e["estado"] == "Respalda" else e
           for e in fila["elementos"]]
    nuevo = resultado_por_reglas(els, fila.get("rec", set()))
    return nuevo, ("" if nuevo == fila["resultado"] else
                   f"recalculado por reglas ({fila['resultado']} → {nuevo}): citas no verificables o resultado incoherente")


def resultado_v071(fila: dict, seguimiento: bool = False) -> tuple[str, str]:
    """Agente v0.7.1 (criterios.md §4):
    1) los elementos «Respalda» con cita no verificable cuentan como «Falta» en el documento citado;
    2) los elementos «Respalda» con cita débil (encabezado, título, propósito, historial, acción declarada) son
       evidencia débil: el resultado no puede ser mejor que O;
    3) en el seguimiento el resultado se recalcula siempre con las reglas; fuera de él, solo si el modelo dio
       Conforme, M u O; y se aplica la regla de ausencia total de resultado_final."""
    nolit = list(fila.get("no_literales", []))
    # El propósito del documento solo lleva la fila a la segunda pasada: no limita el resultado (en las ejecuciones
    # 11 y 12 ese tope dio observaciones sin fundamento). Los demás motivos sí lo limitan a O.
    debiles = [k for k, m in fila.get("debiles", {}).items() if k not in nolit and not m.startswith("el propósito")]
    if not seguimiento and (fila["resultado"] not in ("Conforme", "M", "O") or not nolit and not debiles):
        return resultado_final(fila)  # sin citas débiles ni no verificables: la regla de v0.3.1 (ausencia total)
    els = [dict(e, estado="Falta") if e["codigo"] in nolit and e["estado"] == "Respalda" else e for e in fila["elementos"]]
    nuevo = resultado_por_reglas(els, fila.get("rec", set()))
    if not seguimiento and fila["resultado"] == "O" and nuevo == "Conforme":
        nuevo = "O"  # una observación del modelo no se pierde por el ajuste
    if debiles and nuevo in ("Conforme", "M"):
        nuevo = "O"
    partes = []
    if nolit:
        partes.append(f"{', '.join(nolit)} sin cita verificable → «Falta»")
    if debiles:
        partes.append(f"{', '.join(debiles)} con cita débil → como máximo O")
    motivo = "" if nuevo == fila["resultado"] else f"ajuste del verificador: {'; '.join(partes) or 'recalculado por reglas'}"
    if not seguimiento and nuevo == "N":
        estados = [e["estado"] for e in fila["elementos"]]
        if not any(x in ("Respalda", "Contradicho") for x in estados) and fila.get("id_r", "—") in ("—", ""):
            return "Sin evidencia", motivo + " + regla de ausencia total"
    return nuevo, motivo


def resultado_ajustado(fila: dict) -> tuple[str, str]:
    """Si un resultado favorable (Conforme o M) se apoya en citas que no están en el documento, esos
    elementos se tratan como «Falta» en el documento citado y se recalcula el resultado con las reglas.
    Devuelve (resultado, motivo); el motivo queda vacío si no hay ajuste. No modifica la fila."""
    if fila["resultado"] not in ("Conforme", "M") or not fila.get("no_literales"):
        return fila["resultado"], ""
    els = [dict(e, estado="Falta") if e["codigo"] in fila["no_literales"] else e for e in fila["elementos"]]
    nuevo = resultado_por_reglas(els, fila.get("rec", set()))
    if nuevo == fila["resultado"]:
        return nuevo, ""
    return nuevo, (f"ajuste del verificador: {', '.join(fila['no_literales'])} sin cita verificable en el documento "
                   f"→ se tratan como «Falta»")


def resultado_final(fila: dict) -> tuple[str, str]:
    """Agente v0.3.1: aplica, en este orden,
    1) el ajuste por citas no verificables (resultado_ajustado);
    2) la regla de ausencia total: si el modelo no encontró evidencia de ningún elemento (ni «Respalda» ni «Contradicho»), y la norma no
       exige información documentada para el requisito (ID-R «—»), el resultado es «Sin evidencia», no «N»: el
       silencio de los documentos entregados no prueba un incumplimiento; se pide evidencia.
    Devuelve (resultado, motivo)."""
    res, motivo = resultado_ajustado(fila)
    # Se mira lo que declaró el modelo, antes del ajuste: si citó algo (aunque no sea verificable), encontró el
    # documento que trata el tema, y la falta está en el lugar esperable.
    estados = [e["estado"] for e in fila["elementos"]]
    sin_evidencia = bool(estados) and not any(s in ("Respalda", "Contradicho") for s in estados)
    if res == "N" and sin_evidencia and fila.get("id_r", "—") in ("—", ""):
        return "Sin evidencia", (motivo + " + " if motivo else "") + (
            "regla de ausencia total: ningún documento aporta evidencia y la norma no exige información documentada "
            "→ «Sin evidencia» (se pide evidencia)")
    return res, motivo


def sk03(texto: str, finish: str | None, hallazgos_sk02: list[dict], docs: dict[str, str],
         fecha_base: date, paso: str) -> dict:
    obs = []
    if finish != "STOP" or CIERRE["SK-03"] not in texto:
        _obs(obs, paso, "truncamiento", f"Motivo de fin {finish}")
    rx = re.compile(r"H-\d+")
    hallazgos, planes = {}, {}
    for c in filas(texto, rx):
        if len(c) == 5 and c[1] in ("N", "O", "M"):
            hallazgos[c[0]] = {"id": c[0], "clasificacion": c[1], "requisitos": c[2], "descripcion": c[3], "evidencia": c[4]}
        elif len(c) >= 8:
            planes[c[0]] = {"id": c[0], "correccion": c[1], "accion": c[2], "responsable": c[3], "fecha": c[4],
                            "eficacia": c[5], "estado": c[6], "avance": c[7]}
        else:
            _obs(obs, paso, "formato", f"{c[0]}: fila con {len(c)} columnas")
    todos = "\n".join(norm(t) for t in docs.values())
    cubiertos = " ".join(h["requisitos"] for h in hallazgos.values())
    for r in hallazgos_sk02:
        if not re.search(rf"(?<![\d.]){re.escape(r['id'])}(?![\d.])", cubiertos):
            _obs(obs, paso, "cobertura", f"{r['id']} ({r['resultado']}) no figura en ningún hallazgo")
    for h in hallazgos.values():
        for cita in [x for x in RE_CITA.findall(h["evidencia"]) if len(x) >= 12]:  # omite rótulos como "Falta"
            ref = RE_REF.search(h["evidencia"])
            cat = clasificar_cita(cita, ref.group(1) if ref else None, docs)
            if cat != "literal":
                _obs(obs, paso, "citas", f"{h['id']}: cita {cat} «{cita[:80]}»")
        p = planes.get(h["id"])
        if not p:
            _obs(obs, paso, "plan", f"{h['id']}: sin plan de acción")
            continue
        esperada = (fecha_base + timedelta(days=DIAS[h["clasificacion"]])).isoformat()
        if p["fecha"] != esperada:
            _obs(obs, paso, "fecha", f"{h['id']}: fecha {p['fecha']} distinta de la regla ({esperada})")
        if p["responsable"] != "Por designar" and norm(p["responsable"]) not in todos:
            _obs(obs, paso, "responsable", f"{h['id']}: «{p['responsable']}» no figura en los documentos")
    return {"hallazgos": list(hallazgos.values()), "planes": planes, "observaciones": obs}


# --- SK-03 desde el agente v0.4: el programa arma un hallazgo por cada resultado N, O o M (cobertura completa)
# y el modelo solo redacta, en JSON con esquema fijo (sin tablas que puedan romperse).
CAMPOS_SK03 = ["id", "descripcion", "evidencia", "correccion", "accion", "responsable", "eficacia"]
ESQUEMA_SK03 = {
    "type": "object",
    "properties": {"hallazgos": {"type": "array", "items": {
        "type": "object",
        "properties": {c: {"type": "string"} for c in CAMPOS_SK03},
        "required": CAMPOS_SK03}}},
    "required": ["hallazgos"],
}
ORDEN = {"N": 0, "O": 1, "M": 2}


def armar_hallazgos(nmo: list[dict]) -> list[dict]:
    """Un hallazgo por resultado N, O o M de SK-02, con número, clasificación y requisito asignados por el programa.
    Los elementos con «Falta» o «Contradicho» se indican junto al requisito (p. ej., «6.1.3 E7»)."""
    base = []
    for n, r in enumerate(sorted(nmo, key=lambda x: ORDEN[x["resultado"]]), start=1):
        fallan = [e["codigo"] for e in r.get("elementos", []) if e["estado"] in ("Falta", "Contradicho")]
        base.append({"id": f"H-{n:02d}", "clasificacion": r["resultado"],
                     "requisitos": f"{r['id']} {', '.join(fallan)}".strip(), "fila": r})
    return base


def _json(texto: str):
    t = texto.strip()
    if t.startswith("```"):
        t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    return json.loads(t)


def sk03_json(texto: str, finish: str | None, base: list[dict], docs: dict[str, str], fecha_base: date,
              paso: str) -> dict:
    """Lee la respuesta JSON de SK-03 v0.2. Devuelve hallazgos y planes (mismo formato que sk03) y los N.° que
    faltan o vinieron incompletos, para pedirlos una vez más."""
    obs = []
    if finish != "STOP":
        _obs(obs, paso, "truncamiento", f"Motivo de fin {finish}")
    try:
        datos = _json(texto).get("hallazgos", [])
    except (ValueError, AttributeError) as e:
        _obs(obs, paso, "formato", f"la respuesta no es un JSON válido ({e})")
        datos = []
    esperados = {b["id"]: b for b in base}
    recibidos = {}
    for d in datos if isinstance(datos, list) else []:
        if not isinstance(d, dict) or d.get("id") not in esperados:
            _obs(obs, paso, "cobertura", f"elemento con N.° inesperado: {str(d)[:60]}")
            continue
        vacios = [c for c in CAMPOS_SK03 if not str(d.get(c, "")).strip()]
        if vacios:
            _obs(obs, paso, "formato", f"{d['id']}: campos vacíos ({', '.join(vacios)})")
            continue
        recibidos[d["id"]] = d
    todos = "\n".join(norm(t) for t in docs.values())
    hallazgos, planes = [], {}
    for b in base:
        d = recibidos.get(b["id"])
        if not d:
            continue
        h = {"id": b["id"], "clasificacion": b["clasificacion"], "requisitos": b["requisitos"],
             "descripcion": d["descripcion"].strip(), "evidencia": d["evidencia"].strip()}
        hallazgos.append(h)
        planes[b["id"]] = {"id": b["id"], "correccion": d["correccion"].strip(), "accion": d["accion"].strip(),
                           "responsable": d["responsable"].strip(),
                           "fecha": (fecha_base + timedelta(days=DIAS[b["clasificacion"]])).isoformat(),
                           "eficacia": d["eficacia"].strip(), "estado": "O", "avance": "0"}
        for cita in [x for x in RE_CITA.findall(h["evidencia"]) if len(x) >= 12]:
            ref = RE_REF.search(h["evidencia"])
            cat = clasificar_cita(cita, ref.group(1) if ref else None, docs, tolerancia=True)
            if cat not in ("literal", "aproximada"):
                _obs(obs, paso, "citas", f"{h['id']}: cita {cat} «{cita[:80]}»")
        p = planes[b["id"]]
        if p["responsable"] != "Por designar" and norm(p["responsable"]) not in todos:
            _obs(obs, paso, "responsable", f"{h['id']}: «{p['responsable']}» no figura en los documentos")
    faltan = [b["id"] for b in base if b["id"] not in recibidos]
    return {"hallazgos": hallazgos, "planes": planes, "observaciones": obs, "faltan": faltan}


def sk04(texto: str, finish: str | None, ids_hallazgos: set[str], paso: str) -> dict:
    obs = []
    if finish != "STOP" or CIERRE["SK-04"] not in texto:
        _obs(obs, paso, "truncamiento", f"Motivo de fin {finish}")
    for h in sorted(set(re.findall(r"\bH-\d+|HAL-\d{4}-(?:\d{3}|E\d{2})", texto)) - ids_hallazgos):
        _obs(obs, paso, "hallazgos", f"menciona {h}, que no existe")
    for m in PROHIBIDAS.finditer(texto):
        _obs(obs, paso, "afirmacion", f"expresión no permitida: «{m.group(0)}»")
    cuerpo = texto.split(CIERRE["SK-04"])[0].strip()
    return {"texto": cuerpo, "observaciones": obs}
