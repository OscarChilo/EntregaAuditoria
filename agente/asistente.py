"""Asistente del auditor (agente v0.6). Plan: docs/plan_asistente_auditor.md.

Flujo: instrucción del auditor -> interpretar (function calling de Gemini; si falla, reglas) -> herramienta de datos
(asistente_datos, sin IA) -> redactar (el modelo solo escribe el párrafo central; el programa arma el resto) ->
verificar (código) -> lote de borradores -> el auditor aprueba -> .eml (+ Mailpit si está configurado) y bitácora.

Uso:
  python -m agente.asistente <carpeta de ejecución> "Cita a los implicados mañana a las 10:00 en la Oficina de
      Gestión de la Calidad" --firmante "Nombre Apellido" --cargo-firmante "Auditor interno" [--seco] [--aprobar-todo]
"""

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from agente.asistente_datos import (GRUPO_POR_NOMBRE, NOMBRE_GRUPO, RE_HAL, Contexto,  # noqa: E402
                                    clasificar_necesidad)
from conexion import correo  # noqa: E402
from conexion.config import MODELOS, MODELO_ACTIVO  # noqa: E402

ASISTENTE_VERSION = "0.6.0"
DIR_PLANTILLAS = Path(__file__).resolve().parent / "plantillas_correo"
ARCH_INSTRUCCIONES = Path(__file__).resolve().parent / "asistente_instrucciones.md"
DIR_SALIDA = RAIZ / "resultados_asistente"
AVISO_IA = ("Redactado con ayuda de un asistente de IA y revisado por el auditor antes de su envío "
            "(ISO/IEC 42001, A.8.2).\nDOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.")
ETIQUETA = {"N": "No conformidad", "O": "Observación", "M": "Oportunidad de mejora"}
MAX_CODIGOS_TEXTO = 6

HERRAMIENTAS = [
    {"name": "citar_implicados",
     "description": "Cita a una reunión a los responsables de los hallazgos de la auditoría. El programa obtiene "
                    "los destinatarios de la BD y los agrupa (advertencia, atención, felicitación, informativo).",
     "parameters": {"type": "object", "properties": {
         "fecha": {"type": "string", "description": "AAAA-MM-DD"},
         "hora": {"type": "string", "description": "HH:MM, 24 horas"},
         "lugar": {"type": "string"},
         "que_traer": {"type": "string", "description": "Qué deben traer, si la instrucción lo dice"},
         "grupos": {"type": "array", "items": {"type": "string",
                                               "enum": ["advertencia", "atencion", "felicitacion", "informativo"]},
                    "description": "Solo si la instrucción limita a quiénes citar (p. ej., «solo a los que fallaron» "
                                   "= advertencia). Vacío = todos los implicados."},
         "incluir_cargos": {"type": "array", "items": {"type": "string"},
                            "description": "Cargos adicionales que la instrucción pide convocar (p. ej., «Rectora»)"},
         "nota": {"type": "string", "description": "Otra indicación del auditor para los citados"}},
         "required": ["fecha", "hora", "lugar"]}},
    {"name": "recordar_planes",
     "description": "Recuerda a cada responsable sus acciones de planes de acción vencidas o por vencer.",
     "parameters": {"type": "object", "properties": {
         "dias": {"type": "integer", "description": "Horizonte en días desde hoy (por defecto 30)"},
         "solo_vencidas": {"type": "boolean"}}}},
    {"name": "pedir_evidencia",
     "description": "Solicita a los dueños de proceso la información documentada de los requisitos que quedaron "
                    "«Sin evidencia».",
     "parameters": {"type": "object", "properties": {
         "plazo_respuesta": {"type": "string", "description": "AAAA-MM-DD; por defecto, 7 días desde hoy"},
         "requisitos": {"type": "array", "items": {"type": "string"},
                        "description": "Códigos de requisito, si la instrucción los limita"}}}},
    {"name": "preparar_entrevistas",
     "description": "Prepara la guía de entrevista de cada responsable con preguntas sobre sus hallazgos y requisitos "
                    "dudosos. No envía nada.",
     "parameters": {"type": "object", "properties": {
         "cargos": {"type": "array", "items": {"type": "string"},
                    "description": "Cargos a entrevistar; vacío = todos los implicados"}}}},
    {"name": "consultar",
     "description": "Responde una pregunta sobre la auditoría con los datos de la BD y de la ejecución.",
     "parameters": {"type": "object", "properties": {"pregunta": {"type": "string"}}, "required": ["pregunta"]}},
    {"name": "convocar_reunion",
     "description": "Convoca la reunión de apertura o de cierre de la auditoría (ISO 19011 6.4.3 / 6.4.10) con su "
                    "agenda, y prepara el borrador del acta. Los convocados los obtiene el programa.",
     "parameters": {"type": "object", "properties": {
         "tipo": {"type": "string", "enum": ["apertura", "cierre"]},
         "fecha": {"type": "string", "description": "AAAA-MM-DD"},
         "hora": {"type": "string", "description": "HH:MM, 24 horas"},
         "lugar": {"type": "string"},
         "incluir_cargos": {"type": "array", "items": {"type": "string"},
                            "description": "Cargos adicionales que la instrucción pide convocar"}},
         "required": ["tipo", "fecha", "hora", "lugar"]}},
    {"name": "derivar_no_conformidades",
     "description": "Envía las no conformidades de la auditoría al responsable del registro único de no conformidades "
                    "(Acciones Correctivas, ISO/IEC 27701 10.2), con la relación adjunta.",
     "parameters": {"type": "object", "properties": {
         "incluir_observaciones": {"type": "boolean", "description": "Si la instrucción pide incluir observaciones"},
         "destinatario": {"type": "string", "description": "Cargo destinatario, solo si la instrucción lo indica"}}}},
    {"name": "resumen_direccion",
     "description": "Prepara el resumen ejecutivo de la auditoría para la alta dirección (revisión por la dirección, "
                    "ISO/IEC 27701 9.3) y el correo para enviarlo.",
     "parameters": {"type": "object", "properties": {
         "destinatario": {"type": "string", "description": "Cargo destinatario; por defecto, el Rector o la Rectora"}}}},
    {"name": "revisar_respuestas",
     "description": "Lee las respuestas de los implicados recibidas en la bandeja del equipo auditor, las resume y "
                    "registra sus necesidades para Acciones Correctivas o Capacitación.",
     "parameters": {"type": "object", "properties": {}}},
    {"name": "revisar_equipo_auditor",
     "description": "Revisa la competencia (capacitaciones registradas) y la imparcialidad (si alguien audita su "
                    "propia unidad) del equipo auditor (ISO 19011 cl. 7; ISO/IEC 27701 9.2). No envía nada.",
     "parameters": {"type": "object", "properties": {}}},
]
ACCIONES = {h["name"] for h in HERRAMIENTAS}
ESQ_PARRAFOS = {"type": "object", "properties": {"parrafos": {"type": "array", "items": {
    "type": "object", "properties": {"id": {"type": "string"}, "parrafo": {"type": "string"}},
    "required": ["id", "parrafo"]}}}, "required": ["parrafos"]}
ESQ_GUIAS = {"type": "object", "properties": {"guias": {"type": "array", "items": {
    "type": "object", "properties": {"id": {"type": "string"}, "preguntas": {"type": "array", "items": {"type": "string"}}},
    "required": ["id", "preguntas"]}}}, "required": ["guias"]}


class Gemini:
    """Adaptador a conexion.gemini (se reemplaza por uno falso en las pruebas sin red)."""

    def herramientas(self, instrucciones, contenido, modelo, herramientas):
        from conexion.gemini import generar_con_herramientas
        return generar_con_herramientas(instrucciones, contenido, modelo, herramientas)

    def generar(self, instrucciones, contenido, modelo, temperatura=None, esquema_json=None):
        from conexion.gemini import generar
        return generar(instrucciones, contenido, modelo, temperatura=temperatura, esquema_json=esquema_json)


# ---------------------------------------------------------------- interpretación

MESES = {m: i for i, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                                      "septiembre", "octubre", "noviembre", "diciembre"], 1)}
DIAS = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]


def _sin_tildes(t: str) -> str:
    return t.translate(str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunAEIOUUN"))


def normalizar_fecha(valor: str | None, hoy: date) -> str | None:
    if not valor:
        return None
    t = _sin_tildes(valor.lower().strip())
    try:
        return date.fromisoformat(t[:10]).isoformat()
    except ValueError:
        pass
    if "pasado manana" in t:
        return (hoy + timedelta(days=2)).isoformat()
    if "manana" in t:
        return (hoy + timedelta(days=1)).isoformat()
    if re.search(r"\bhoy\b", t):
        return hoy.isoformat()
    m = re.search(r"(\d{1,2}) de (" + "|".join(MESES) + r")(?: de (\d{4}))?", t)
    if m:
        anio = int(m.group(3) or hoy.year)
        d = date(anio, MESES[m.group(2)], int(m.group(1)))
        return (d if d >= hoy or m.group(3) else date(anio + 1, d.month, d.day)).isoformat()
    for i, nombre in enumerate(DIAS):
        if re.search(rf"\b{nombre}\b", t):
            return (hoy + timedelta(days=(i - hoy.weekday() - 1) % 7 + 1)).isoformat()
    return None


def normalizar_hora(valor: str | None) -> str | None:
    if not valor:
        return None
    t = valor.lower().replace(".", "").strip()
    m = re.search(r"(\d{1,2})(?:[:h](\d{2}))?\s*(am|pm|de la manana|de la tarde|de la noche)?", _sin_tildes(t))
    if not m:
        return None
    h, mi, suf = int(m.group(1)), int(m.group(2) or 0), m.group(3) or ""
    if suf in ("pm", "de la tarde", "de la noche") and h < 12:
        h += 12
    if suf == "am" and h == 12:
        h = 0
    return f"{h:02d}:{mi:02d}" if 0 <= h < 24 and 0 <= mi < 60 else None


def _fecha_hora_lugar(t: str, instruccion: str, hoy: date, params: dict):
    fecha = normalizar_fecha(t, hoy)
    if fecha:
        params["fecha"] = fecha
    h = re.search(r"a las? (\d{1,2}(?:[:h]\d{2})?\s*(?:a\.?\s?m\.?|p\.?\s?m\.?|de la (?:manana|tarde|noche))?)", t)
    if h and normalizar_hora(h.group(1)):
        params["hora"] = normalizar_hora(h.group(1))
    lugar = re.search(r"\ben (?:la |el )?((?:oficina|sala|auditorio|aula|despacho|local|ambiente)[^,.;]*?)"
                      r"(?=,|\.|;| para | que | a las | manana| el \w+ \d|$)", instruccion, re.I)
    if lugar:
        params["lugar"] = lugar.group(1).strip()


def interpretar_reglas(instruccion: str, hoy: date) -> dict:
    """Respaldo sin IA (modo --seco o Gemini no disponible). Cubre las formas habituales de pedir cada caso."""
    t = _sin_tildes(instruccion.lower())
    params: dict = {}
    cita = re.search(r"\bcit|convoc|reun|llam|presente", t)
    if re.search(r"apertura|cierre", t) and (cita or "reunion" in t):
        accion = "convocar_reunion"
        params["tipo"] = "apertura" if "apertura" in t else "cierre"
        _fecha_hora_lugar(t, instruccion, hoy, params)
    elif re.search(r"respond|respuesta|contestaron|que dijeron", t):
        accion = "revisar_respuestas"
    elif re.search(r"equipo auditor|competencia|imparcial|independen", t):
        accion = "revisar_equipo_auditor"
    elif not cita and re.search(r"acciones correctivas|deriv|no conformidades", t):
        accion = "derivar_no_conformidades"
        if re.search(r"observacion", t):
            params["incluir_observaciones"] = True
    elif not cita and re.search(r"resumen|resume|informe ejecutivo", t):
        accion = "resumen_direccion"
    elif instruccion.strip().startswith("¿") or instruccion.strip().endswith("?"):
        accion = "consultar"
        params["pregunta"] = instruccion
    elif re.search(r"entrevist", t):
        accion = "preparar_entrevistas"
    elif not cita and re.search(r"evidencia|documentos? que falta", t):
        accion = "pedir_evidencia"
        f = re.search(r"(?:hasta|antes del?|plazo)\s+(?:el\s+)?([^,.;]+)", t)
        if f and normalizar_fecha(f.group(1), hoy):
            params["plazo_respuesta"] = normalizar_fecha(f.group(1), hoy)
    elif not cita and re.search(r"recuerd|recordatorio|vencid|por vencer|venc", t):
        accion = "recordar_planes"
        m = re.search(r"(\d+)\s*dias", t)
        params["dias"] = int(m.group(1)) if m else (7 if "semana" in t else 30)
        if re.search(r"solo (a )?(los |las )?(que )?(ya )?vencid", t):
            params["solo_vencidas"] = True
    elif cita:
        accion = "citar_implicados"
        _fecha_hora_lugar(t, instruccion, hoy, params)
        traer = re.search(r"(?:que traigan|traer|trayendo)\s+([^.;]+)", instruccion, re.I)
        if traer:
            params["que_traer"] = traer.group(1).strip()
        grupos = []
        if re.search(r"(fallaron|incumpl|no cumpl|advert)", t):
            grupos.append("advertencia")
        if re.search(r"(van bien|cumplieron|felicit)", t):
            grupos.append("felicitacion")
        if re.search(r"\bsolo\b", t) and grupos:
            params["grupos"] = grupos
    elif "?" in instruccion or re.search(r"^(quien|que|cual|cuant|cuando|donde)", t):
        accion = "consultar"
        params["pregunta"] = instruccion
    else:
        return {"accion": None, "params": {}, "texto": "No identifiqué qué tarea pide. Puedo citar a los implicados, "
                "convocar la reunión de apertura o de cierre, recordar planes por vencer, pedir evidencia, preparar "
                "entrevistas, derivar no conformidades, resumir para la dirección, revisar respuestas o el equipo "
                "auditor, o responder consultas."}
    return {"accion": accion, "params": params, "texto": ""}


def _procedencia(instruccion: str, accion: str, p: dict) -> list[str]:
    """Avisos cuando un dato de la citación no aparece en la instrucción (posible invención del modelo)."""
    if accion not in ("citar_implicados", "convocar_reunion"):
        return []
    t = _sin_tildes(instruccion.lower())
    avisos = []
    if p.get("hora") and not re.search(rf"\b{int(p['hora'][:2]) % 12 or 12}\b|\b{p['hora'][:2]}\b", t):
        avisos.append(f"La hora {p['hora']} no aparece en su instrucción: confírmela.")
    if p.get("lugar"):
        palabras = [w for w in re.findall(r"\w+", _sin_tildes(p["lugar"].lower())) if len(w) > 3]
        if palabras and not any(w in t for w in palabras):
            avisos.append(f"El lugar «{p['lugar']}» no aparece en su instrucción: confírmelo.")
    if p.get("fecha") and not re.search(r"manana|hoy|lunes|martes|miercoles|jueves|viernes|sabado|domingo|\d", t):
        avisos.append(f"La fecha {p['fecha']} no aparece en su instrucción: confírmela.")
    return avisos


def validar(accion: str | None, params: dict, hoy: date) -> tuple[dict, list[str]]:
    """Normaliza los argumentos y devuelve (params, faltan)."""
    p = {k: v for k, v in (params or {}).items() if v not in (None, "", [])}
    faltan = []
    if accion in ("citar_implicados", "convocar_reunion"):
        p["fecha"] = normalizar_fecha(p.get("fecha"), hoy)
        p["hora"] = normalizar_hora(p.get("hora"))
        if p["fecha"] and p["fecha"] < hoy.isoformat():
            p["fecha"] = None
        faltan = [c for c in ("fecha", "hora", "lugar") if not p.get(c)]
        if accion == "citar_implicados":
            p["grupos"] = [g for g in p.get("grupos", []) if g in GRUPO_POR_NOMBRE]
        elif p.get("tipo") not in ("apertura", "cierre"):
            faltan.insert(0, "tipo (apertura o cierre)")
    elif accion == "recordar_planes":
        p["dias"] = max(0, min(int(p.get("dias") or 30), 365))
    elif accion == "pedir_evidencia":
        p["plazo_respuesta"] = normalizar_fecha(p.get("plazo_respuesta"), hoy) or (hoy + timedelta(days=7)).isoformat()
    elif accion == "consultar":
        faltan = [] if p.get("pregunta") else ["pregunta"]
    return p, faltan


def interpretar(instruccion: str, ctx: Contexto, hoy: date, modelo: str, llm=None) -> dict:
    """{accion, params, faltan, texto, origen, avisos, uso}. Con llm=None se usan las reglas (modo sin IA)."""
    avisos, uso = [], None
    if llm is None:
        r, origen = interpretar_reglas(instruccion, hoy), "reglas"
    else:
        contenido = (f"Fecha de hoy: {correo.fecha_legible(hoy.isoformat())} ({hoy.isoformat()}).\n"
                     f"Auditoría: {ctx.auditoria} — {ctx.plan.get('nombre', '')}.\n"
                     f"Instrucción del auditor: {instruccion}")
        g = llm.herramientas(ARCH_INSTRUCCIONES.read_text(encoding="utf-8"), contenido, modelo, HERRAMIENTAS)
        uso = g.get("uso")
        if "error" in g:
            r, origen = interpretar_reglas(instruccion, hoy), "reglas"
            avisos.append(f"Gemini no respondió ({g['error'][:80]}): interpreté la instrucción con reglas; revise "
                          "los datos antes de continuar.")
        elif g["llamadas"] and g["llamadas"][0]["nombre"] in ACCIONES:
            r, origen = {"accion": g["llamadas"][0]["nombre"], "params": g["llamadas"][0]["args"], "texto": ""}, "modelo"
        else:
            r, origen = {"accion": None, "params": {}, "texto": g.get("texto") or "No entendí la instrucción."}, "modelo"
    params, faltan = validar(r["accion"], r["params"], hoy)
    # Un dato de la citación que no está en la instrucción no se acepta: se pregunta (el modelo tiende a completarlo)
    for aviso in _procedencia(instruccion, r["accion"], params):
        campo = next(c for c in ("hora", "lugar", "fecha") if aviso.startswith(f"La {c}") or aviso.startswith(f"El {c}"))
        dato = aviso.split(" no aparece")[0]
        avisos.append(f"Descarté {dato[0].lower() + dato[1:]}: no estaba en su instrucción.")
        params[campo] = None
        faltan.append(campo)
    faltan = [c for c in ("tipo (apertura o cierre)", "fecha", "hora", "lugar", "pregunta") if c in faltan]
    texto = r["texto"]
    if faltan and not texto:
        pasada = "fecha" in faltan and normalizar_fecha((r["params"] or {}).get("fecha"), hoy)
        texto = ("La fecha indicada es anterior a hoy. " if pasada else "") + \
            "Para continuar me falta: " + ", ".join(faltan) + ". ¿Me lo indica?"
    return {"accion": r["accion"], "params": params, "faltan": faltan, "texto": texto, "origen": origen,
            "avisos": avisos, "uso": uso, "instruccion": instruccion}


# ---------------------------------------------------------------- redacción

def plantilla(nombre: str) -> dict:
    texto = (DIR_PLANTILLAS / f"{nombre}.md").read_text(encoding="utf-8")
    rafa = re.search(r"## RAFA\n(.*?)(?=\n## |\Z)", texto, re.S).group(1).strip()
    respaldo = re.search(r"## Respaldo\n(.*?)(?=\n## |\Z)", texto, re.S).group(1).strip()
    return {"rafa": rafa, "respaldo": " ".join(respaldo.split())}


RE_FECHA_HORA = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}:\d{2}\b|\b\d{1,2} de (?:" + "|".join(MESES) + r")\b", re.I)
RE_AMENAZA = re.compile(r"sanci[oó]n|despid|disciplinari|destituc|denuncia|multa|castig", re.I)


def codigos_mal_escritos(texto: str) -> list[str]:
    """«HAL-…» que no tiene la forma HAL-AAAA-NNN o HAL-AAAA-ENN (p. ej., «HAL-2034» por «HAL-2026-034»)."""
    return sorted({c for c in re.findall(r"HAL-[A-Za-z0-9-]*[A-Za-z0-9]", texto) if not RE_HAL.fullmatch(c)})


def menciona_persona(texto: str, nombres: list[str]) -> bool:
    """Nombre completo (sin distinguir mayúsculas) o apellido con mayúscula inicial como palabra completa: así
    «salas», «torres» o «rojas» como palabras comunes no cuentan, pero «Salas» o «Torres» sí."""
    bajo = texto.lower()
    for n in nombres:
        if " " in n:
            if n.lower() in bajo:
                return True
        elif re.search(rf"(?<![\wÁÉÍÓÚáéíóúÑñ]){re.escape(n)}(?![\wÁÉÍÓÚáéíóúÑñ])", texto):
            return True
    return False


def verificar_parrafo(texto: str, permitidos: set[str], nombres: list[str]) -> list[str]:
    problemas = []
    ajenos = set(RE_HAL.findall(texto)) - permitidos
    if ajenos:
        problemas.append("menciona hallazgos de otra persona: " + ", ".join(sorted(ajenos)))
    mal = codigos_mal_escritos(texto)
    if mal:
        problemas.append("códigos mal escritos: " + ", ".join(mal))
    if RE_FECHA_HORA.search(texto):
        problemas.append("incluye fechas u horas (van en las indicaciones)")
    if re.search(r"@|https?://|www\.", texto):
        problemas.append("incluye correos o enlaces")
    if menciona_persona(texto, nombres):
        problemas.append("menciona a una persona por su nombre")
    if re.match(r"\s*(estimad|señor|sr\.|sra\.|apreciad)", texto, re.I):
        problemas.append("empieza con un saludo (el saludo lo agrega el programa)")
    if RE_AMENAZA.search(texto):
        problemas.append("usa términos de sanción o amenaza")
    n = len(texto.split())
    if n < 25 or n > 150:
        problemas.append(f"longitud fuera de rango ({n} palabras)")
    return problemas


def _lista_codigos(codigos: list[str], maximo: int = MAX_CODIGOS_TEXTO) -> str:
    if len(codigos) <= maximo:
        return ", ".join(codigos)
    return ", ".join(codigos[:maximo]) + f" y {len(codigos) - maximo} más (ver la lista)"


def _n(k: int, singular: str, plural: str) -> str:
    return f"{k} {singular if k == 1 else plural}"


def redactar(nombre_plantilla: str, personas: list[dict], ctx: Contexto, modelo: str, llm=None) -> dict:
    """{user_id: {"parrafo", "origen", "avisos"}}. Una llamada por plantilla (todas sus personas juntas).
    Al modelo solo se le envían cargos, códigos y resúmenes: nunca nombres ni correos."""
    pl = plantilla(nombre_plantilla)
    propuestos, error = {}, None
    if llm is not None and personas:
        datos = [{"id": str(p["user_id"]), "cargo": p["cargo"],
                  "items": [{k: i.get(k) for k in ("codigo", "tipo", "estado", "requisito", "resumen") if i.get(k)}
                            for i in p["items"]], **({"contexto": p["contexto"]} if p.get("contexto") else {})}
                 for p in personas]
        comun = (DIR_PLANTILLAS / "comun.md").read_text(encoding="utf-8")
        r = llm.generar(comun + "\n\n# Esta plantilla\n" + pl["rafa"],
                        f"Auditoría: {ctx.auditoria}.\nPersonas (JSON):\n{json.dumps(datos, ensure_ascii=False)}",
                        modelo, temperatura=0.4, esquema_json=ESQ_PARRAFOS)
        if "error" in r:
            error = r["error"][:80]
        else:
            try:
                propuestos = {x["id"]: x["parrafo"].strip() for x in json.loads(r["texto"])["parrafos"]}
            except (ValueError, KeyError, TypeError):
                error = "respuesta del modelo no legible"
    nombres = ctx.nombres()
    out = {}
    for p in personas:
        principales = p.get("principales") or \
            [i["codigo"] for i in p["items"] if i.get("grupo", p.get("grupo")) == p.get("grupo")] or p["codigos"]
        respaldo = pl["respaldo"].format(auditoria=ctx.auditoria,
                                         codigos=_lista_codigos(principales, p.get("max_codigos", MAX_CODIGOS_TEXTO)))
        texto = propuestos.get(str(p["user_id"]))
        if llm is None:
            out[p["user_id"]] = {"parrafo": respaldo, "origen": "plantilla (sin IA)", "avisos": []}
        elif not texto:
            out[p["user_id"]] = {"parrafo": respaldo, "origen": "plantilla (respaldo)",
                                 "avisos": [f"El modelo no redactó este párrafo ({error or 'sin respuesta'}); "
                                            "se usó el texto de respaldo."]}
        else:
            problemas = verificar_parrafo(texto, set(p["codigos"]) | _reaperturas(ctx, p["codigos"]), nombres)
            if problemas:
                out[p["user_id"]] = {"parrafo": respaldo, "origen": "plantilla (respaldo)",
                                     "avisos": ["El párrafo del modelo no pasó la verificación (" + "; ".join(problemas)
                                                + "); se usó el texto de respaldo."]}
            else:
                out[p["user_id"]] = {"parrafo": texto, "origen": f"modelo ({modelo})", "avisos": []}
    return out


def _saludo(p: dict) -> str:
    fem = re.match(r"(Jefa|Directora|Rectora|Vicerrectora|Subdirectora|Auditora|Secretaria)\b", p["cargo"])
    return f"{'Estimada' if fem else 'Estimado'} {p['nombre']},\n{p['cargo']}:"


def _linea_item(i: dict) -> str:
    if i["tipo"] == "seguimiento":
        et = f"Seguimiento: {i['estado']}" + (f", reabierto como {i['reapertura']}" if i.get("reapertura") else "")
    else:
        et = ETIQUETA.get(i["estado"], i["estado"]) + (f" (reabre {i['reapertura']})" if i.get("reapertura") else "")
    return f"- {i['codigo']} · {et} · req. {i['requisito']} — {i['resumen']}"


def _firma(firmante: str, cargo_firmante: str, ctx: Contexto) -> list[str]:
    pie = cargo_firmante if "equipo auditor" in cargo_firmante.lower() else f"{cargo_firmante} · Equipo auditor"
    return ["Atentamente,", "", firmante, f"{pie} · {ctx.auditoria}", "", "—", AVISO_IA]


def cuerpo_citacion(p: dict, prm: dict, parrafo: str, firmante: str, cargo_firmante: str, ctx: Contexto) -> str:
    l = [_saludo(p), "", parrafo, "", "Indicaciones del auditor",
         f"- Fecha: {correo.fecha_legible(prm['fecha'])}", f"- Hora: {prm['hora']}", f"- Lugar: {prm['lugar']}"]
    if prm.get("que_traer"):
        l.append(f"- Traer: {prm['que_traer']}")
    if prm.get("nota"):
        l.append(f"- Nota: {prm['nota']}")
    atencion = [i for i in p["items"] if i["grupo"] in ("G1", "G2")]
    reconoce = [i for i in p["items"] if i["grupo"] == "G3"]
    fijo = {"G1": "Le pedimos responder a este correo antes de la reunión indicando qué necesita su unidad para "
                  "cumplir (recursos, capacitación, plazo o apoyo de otra área). Su respuesta se trasladará al plan de "
                  "acción o a Capacitación, según corresponda.",
            "G2": "Si prevé alguna dificultad para cumplir los plazos, indíquelo en su respuesta.",
            "G3": "Le invitamos a compartir en la reunión cómo lo lograron, para replicar la práctica en otras áreas.",
            "G4": "Se le convoca como parte del proceso auditado; no tiene hallazgos a su cargo."}[p["grupo"]]
    l += ["", fijo]
    if atencion:
        l += ["", "Hallazgos a su cargo que requieren atención"] + [_linea_item(i) for i in atencion]
    if reconoce:
        l += ["", "Acciones verificadas como eficaces (reconocimiento)"] + [_linea_item(i) for i in reconoce]
    return "\n".join(l + [""] + _firma(firmante, cargo_firmante, ctx))


ASUNTO_CITACION = {"G1": "Citación — atención requerida sobre hallazgos de auditoría",
                   "G2": "Citación — seguimiento de compromisos pendientes",
                   "G3": "Citación — reconocimiento por acciones eficaces",
                   "G4": "Citación a reunión de auditoría"}


# ---------------------------------------------------------------- preparación de cada caso

def _borrador(p: dict, grupo: str, asunto: str, cuerpo: str, red: dict) -> dict:
    return {"id": str(p["user_id"]), "para": p["correo"], "nombre": p["nombre"], "cargo": p["cargo"],
            "cargos_registrados": p.get("cargos_registrados") or [p.get("cargo_registrado", p["cargo"])],
            "resolucion": p.get("motivo", ""), "grupo": grupo, "codigos": p["codigos"], "asunto": asunto,
            "cuerpo": cuerpo, "origen_texto": red["origen"], "avisos": list(red["avisos"]), "estado": "borrador"}


def verificar_borrador(b: dict, permitidos: set[str]) -> list[str]:
    problemas = []
    if not correo.permitido(b["para"]):
        problemas.append(f"destinatario fuera de {correo.DOMINIO_PERMITIDO}")
    ajenos = set(RE_HAL.findall(b["cuerpo"])) - permitidos
    if ajenos:
        problemas.append("el correo menciona hallazgos que no son de esta persona: " + ", ".join(sorted(ajenos)))
    return problemas


def preparar(interp: dict, ctx: Contexto, hoy: date, firmante: str, cargo_firmante: str, modelo: str,
             llm=None) -> dict:
    accion, prm = interp["accion"], interp["params"]
    lote = {"version": ASISTENTE_VERSION, "creado": datetime.now().isoformat(timespec="seconds"),
            "hoy": hoy.isoformat(), "auditoria": ctx.auditoria, "ejecucion": ctx.carpeta.name,
            "instruccion": interp.get("instruccion", ""), "accion": accion, "params": prm,
            "interpretacion": {k: interp.get(k) for k in ("origen", "avisos")},
            "firmante": {"nombre": firmante, "cargo": cargo_firmante},
            "modelo": modelo if llm else "sin IA", "borradores": [], "sin_resolver": [], "documento": "",
            "respuesta": "", "avisos": [], "asignaciones_del_auditor": ctx.asignaciones,
            "documento_nombre": "", "archivos": {}, "adjuntar": []}
    if accion == "citar_implicados":
        imp = ctx.implicados(prm.get("grupos"), prm.get("incluir_cargos"))
        lote["sin_resolver"] = imp["sin_resolver"]
        titulo = f"Reunión de auditoría {ctx.auditoria}"
        lote["ics"] = correo.ics(titulo, prm["fecha"], prm["hora"], prm["lugar"],
                                 f"Citación del equipo auditor ({ctx.auditoria}).")
        for g in ("G1", "G2", "G3", "G4"):
            personas = [p for p in imp["personas"] if p["grupo"] == g]
            if not personas:
                continue
            red = redactar(f"citacion_{g}", personas, ctx, modelo, llm)
            for p in personas:
                asunto = (f"[{ctx.auditoria}] {ASUNTO_CITACION[g]} — {correo.fecha_legible(prm['fecha'])}, "
                          f"{prm['hora']}")
                cuerpo = cuerpo_citacion(p, prm, red[p["user_id"]]["parrafo"], firmante, cargo_firmante, ctx)
                lote["borradores"].append(_borrador(p, g, asunto, cuerpo, red[p["user_id"]]))
    elif accion == "recordar_planes":
        datos = ctx.planes_por_vencer(hoy, prm["dias"])
        if prm.get("solo_vencidas"):
            for p in datos["personas"]:
                p["items"] = [i for i in p["items"] if i["vencida"]]
                p["codigos"] = [i["codigo"] for i in p["items"]]
            datos["personas"] = [p for p in datos["personas"] if p["items"]]
        lote["sin_resolver"] = datos["sin_resolver"]
        red = redactar("recordatorio", datos["personas"], ctx, modelo, llm)
        for p in datos["personas"]:
            vencidas = sum(i["vencida"] for i in p["items"])
            filas = [f"- {i['codigo']} · plazo {i['plazo']} · "
                     f"{'VENCIDA hace ' + str(-i['dias']) + ' días' if i['vencida'] else 'vence en ' + str(i['dias']) + ' días'}"
                     f" · avance {i['avance']} % — {i['resumen']}" for i in p["items"]]
            cuerpo = "\n".join([_saludo(p), "", red[p["user_id"]]["parrafo"], "", "Acciones a su cargo"] + filas +
                               ["", "Si necesita ampliar un plazo, solicítelo con su justificación antes del vencimiento.",
                                ""] + _firma(firmante, cargo_firmante, ctx))
            asunto = (f"[{ctx.auditoria}] Recordatorio de planes de acción"
                      + (f" — {vencidas} vencida(s)" if vencidas else ""))
            lote["borradores"].append(_borrador(p, "Recordatorio", asunto, cuerpo, red[p["user_id"]]))
    elif accion == "pedir_evidencia":
        datos = ctx.sin_evidencia(prm.get("requisitos"))
        lote["sin_resolver"] = datos["sin_resolver"]
        red = redactar("solicitud_evidencia", datos["personas"], ctx, modelo, llm)
        for p in datos["personas"]:
            filas = [f"- {i['codigo']} — {i['resumen']} ({i['motivo']})" for i in p["items"]]
            cuerpo = "\n".join([_saludo(p), "", red[p["user_id"]]["parrafo"], "",
                                f"Plazo de respuesta: {correo.fecha_legible(prm['plazo_respuesta'])}", "",
                                f"Requisitos sin evidencia ({len(filas)})"] + filas + [""] +
                               _firma(firmante, cargo_firmante, ctx))
            asunto = f"[{ctx.auditoria}] Solicitud de evidencia — {len(filas)} requisito(s)"
            lote["borradores"].append(_borrador(p, "Solicitud de evidencia", asunto, cuerpo, red[p["user_id"]]))
    elif accion == "preparar_entrevistas":
        lote["documento"], lote["avisos"] = guia_entrevistas(ctx, prm.get("cargos"), modelo, llm)
    elif accion == "consultar":
        lote["respuesta"], lote["avisos"] = responder(prm["pregunta"], ctx, hoy, modelo, llm)
    elif accion == "convocar_reunion":
        preparar_reunion(lote, prm, ctx, firmante, cargo_firmante, modelo, llm)
    elif accion == "derivar_no_conformidades":
        preparar_derivacion(lote, prm, ctx, firmante, cargo_firmante, modelo, llm)
    elif accion == "resumen_direccion":
        preparar_resumen(lote, prm, ctx, hoy, firmante, cargo_firmante, modelo, llm)
    elif accion == "revisar_respuestas":
        lote["documento"], lote["avisos"] = revisar_respuestas(ctx, firmante)
        lote["documento_nombre"] = "respuestas_recibidas.md"
    elif accion == "revisar_equipo_auditor":
        lote["documento"], lote["avisos"] = revisar_equipo(ctx)
        lote["documento_nombre"] = "revision_equipo_auditor.md"
    if accion == "preparar_entrevistas":
        lote["documento_nombre"] = "guia_entrevistas.md"
    for b in lote["borradores"]:
        b["avisos"] += verificar_borrador(b, set(b["codigos"]) | _reaperturas(ctx, b["codigos"]))
    return lote


# ---------------------------------------------------------------- casos 5–7, 9 y 10

def _un_parrafo(nombre_plantilla: str, descripcion: str, items: list[dict], codigos: list[str], contexto: str,
                ctx: Contexto, modelo: str, llm=None, principales: list[str] | None = None) -> dict:
    """Un solo párrafo para todos los destinatarios (reuniones, derivación, resumen). Reutiliza redactar().
    En el texto de respaldo se nombran a lo sumo 3 códigos de `principales` (el resto va en la lista o el adjunto)."""
    p = {"user_id": "todos", "cargo": descripcion, "items": items, "codigos": codigos, "contexto": contexto,
         "principales": principales, "max_codigos": 3}
    return redactar(nombre_plantilla, [p], ctx, modelo, llm)["todos"]


def _datos_plan(ctx: Contexto) -> list[str]:
    from agente.bd import anonimizar
    equipo = "; ".join(f"{e['rol']}: {e['cargo']}" for e in ctx.equipo_auditor()) or \
        anonimizar(ctx.plan.get("equipo", "—"), ctx.bd.personas())
    return [f"- Objetivo: {ctx.plan.get('objetivo', '—')}", f"- Alcance: {ctx.plan.get('alcance', '—')}",
            f"- Criterios: {ctx.plan.get('criterios', '—')}",
            f"- Periodo de la auditoría: {ctx.plan.get('inicio', '—')} a {ctx.plan.get('fin', '—')}",
            f"- Equipo auditor: {equipo}"]


AGENDA = {
    "apertura": ("ISO 19011:2026 6.4.3", [
        "Presentación del equipo auditor y de sus funciones.",
        "Confirmación del objetivo, el alcance y los criterios de la auditoría.",
        "Confirmación del plan de auditoría: actividades, fechas y reunión de cierre.",
        "Canales de comunicación entre el equipo auditor y las áreas.",
        "Preguntas de los participantes."]),
    "cierre": ("ISO 19011:2026 6.4.10", [
        "Presentación de los hallazgos y las conclusiones de la auditoría.",
        "Alcance de la evidencia: se revisó una muestra de la información disponible.",
        "Forma de informar los resultados (informe de auditoría).",
        "Tratamiento de los hallazgos, plazo de los planes de acción y consecuencias de no atenderlos.",
        "Seguimiento: verificación de la eficacia en la siguiente auditoría (ISO 19011:2026 6.7).",
        "Preguntas y acuerdos."]),
}


def _cifras(res: dict) -> list[str]:
    seg = {}
    for s in res["seguimiento"]:
        seg[s["resultado"]] = seg.get(s["resultado"], 0) + 1
    l = [f"- Requisitos verificados: {res['requisitos']} ("
         + ", ".join(f"{k}: {v}" for k, v in sorted(res["lista"].items())) + ")",
         "- Hallazgos: " + ", ".join([_n(res['por_clase'].get('N', 0), "no conformidad", "no conformidades"),
                                     _n(res['por_clase'].get('O', 0), "observación", "observaciones"),
                                     _n(res['por_clase'].get('M', 0), "oportunidad de mejora",
                                        "oportunidades de mejora")])]
    if seg:
        l.append("- Seguimiento de hallazgos anteriores: " + ", ".join(f"{v} {k}" for k, v in sorted(seg.items())))
    l.append("- Estado: " + ("revisados por el equipo auditor" if res["revisado"] else
                             "propuestas del agente pendientes de revisión del equipo auditor"))
    return l


def preparar_reunion(lote: dict, prm: dict, ctx: Contexto, firmante: str, cargo_firmante: str, modelo: str, llm):
    tipo = prm["tipo"]
    conv = ctx.convocados_reunion(tipo, prm.get("incluir_cargos"))
    lote["sin_resolver"] = conv["sin_resolver"]
    norma, agenda = AGENDA[tipo]
    res = ctx.resultados()
    titulo = f"Reunión de {tipo} — {ctx.auditoria}"
    lote["ics"] = correo.ics(titulo, prm["fecha"], prm["hora"], prm["lugar"], f"Agenda según {norma}.")
    red = _un_parrafo(f"reunion_{tipo}", f"convocados a la reunión de {tipo}", [], [],
                      f"Objetivo: {ctx.plan.get('objetivo', '')}", ctx, modelo, llm)
    for p in conv["personas"]:
        l = [_saludo(p), "", red["parrafo"], "", "Indicaciones del auditor",
             f"- Fecha: {correo.fecha_legible(prm['fecha'])}", f"- Hora: {prm['hora']}", f"- Lugar: {prm['lugar']}",
             f"- Motivo de su convocatoria: {'; '.join(p['motivos'])}", "", f"Agenda ({norma})"]
        l += [f"{k}. {a}" for k, a in enumerate(agenda, 1)] + ["", "Datos de la auditoría"] + _datos_plan(ctx)
        if tipo == "cierre":
            l += ["", "Resultados generales que se presentarán"] + _cifras(res)
        cuerpo = "\n".join(l + [""] + _firma(firmante, cargo_firmante, ctx))
        asunto = (f"[{ctx.auditoria}] Convocatoria a la reunión de {tipo} — {correo.fecha_legible(prm['fecha'])}, "
                  f"{prm['hora']}")
        lote["borradores"].append(_borrador(dict(p, codigos=[]), f"Reunión de {tipo}", asunto, cuerpo, red))
    # Borrador del acta (lo completa el auditor durante la reunión)
    a = [f"# Acta de la reunión de {tipo} — {ctx.auditoria}", "",
         f"> Borrador preparado por el asistente del auditor ({norma}). Se completa durante la reunión. "
         "DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.", "",
         f"- Fecha y hora: {correo.fecha_legible(prm['fecha'])}, {prm['hora']}", f"- Lugar: {prm['lugar']}",
         f"- Preside: auditor(a) líder ({next((e['cargo'] for e in ctx.equipo_auditor() if 'líder' in e['rol']), '—')})",
         "", "## Datos de la auditoría", ""] + _datos_plan(ctx) + \
        ["", "## Asistencia", "", "| Cargo | Motivo | Asistió | Firma |", "|---|---|---|---|"] + \
        [f"| {p['cargo']} | {'; '.join(p['motivos'])} |  |  |" for p in conv["personas"]] + \
        ["", "## Agenda y desarrollo", ""]
    for k, item in enumerate(agenda, 1):
        a += [f"### {k}. {item}", "", "Desarrollo: …", ""]
    if tipo == "cierre":
        a += ["## Resultados presentados", ""] + _cifras(res) + \
             ["", "| Hallazgo | Clasificación | Requisito | Responsable | Fecha compromiso |", "|---|---|---|---|---|"]
        for h in res["hallazgos"]:
            pl = res["planes"].get(h["N.°"], {})
            a.append(f"| {h['N.°']} | {h['clas']} | {h['Requisitos']} | {pl.get('Responsable', '—')} | "
                     f"{pl.get('Fecha compromiso', '—')} |")
        a += ["", "Plazo acordado para presentar los planes de acción: …", ""]
    a += ["## Acuerdos", "", "| Acuerdo | Responsable | Plazo |", "|---|---|---|", "|  |  |  |", "",
          "## Firmas", "", "Auditor(a) líder: ____________________    Representante de la dirección: ____________________"]
    lote["documento"], lote["documento_nombre"] = "\n".join(a) + "\n", f"acta_reunion_{tipo}.md"


def _csv_texto(filas: list[dict]) -> str:
    import io
    buf = io.StringIO()
    if filas:
        w = csv.DictWriter(buf, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    return buf.getvalue()


def preparar_derivacion(lote: dict, prm: dict, ctx: Contexto, firmante: str, cargo_firmante: str, modelo: str, llm):
    ncs = ctx.no_conformidades(bool(prm.get("incluir_observaciones")))
    if not ncs:
        lote["avisos"].append("No hay no conformidades para derivar en esta ejecución.")
        return
    cargo = prm.get("destinatario") or ctx.dueno_registro_nc()
    dest = ctx.resolver(cargo)
    if not dest:
        lote["sin_resolver"] = [{"codigo": "—", "responsable": cargo, "estado": "destinatario de la derivación"}]
        return
    if not ctx.revision:
        lote["avisos"].append("Los hallazgos aún no tienen revisión del equipo (revision_equipo.csv): se derivan como "
                              "propuestas del agente.")
    sin = [n["Hallazgo"] for n in ncs if n["Responsable hoy"] == "SIN RESOLVER"]
    if sin:
        lote["avisos"].append("Responsable sin resolver en: " + ", ".join(sin) + " (se derivan igual; ACC lo asigna).")
    codigos = [n["Hallazgo"] for n in ncs]
    reabre = [n["Reabre"] for n in ncs if n["Reabre"]]
    items = [{"codigo": n["Hallazgo"], "estado": n["Clasificación"], "requisito": n["Requisito"],
              "resumen": n["Descripción"][:120]} for n in ncs[:6]]
    red = _un_parrafo("derivacion_acc", f"{cargo} (responsable del registro único de no conformidades)", items, codigos,
                      f"{len(ncs)} hallazgos; reabren hallazgos anteriores: {', '.join(reabre) or 'ninguno'}",
                      ctx, modelo, llm, principales=codigos)
    nombre = f"no_conformidades_{ctx.auditoria}.csv"
    lote["archivos"] = {nombre: _csv_texto(ncs)}
    lote["adjuntar"] = [nombre]
    filas = [f"- {n['Hallazgo']}{' (reabre ' + n['Reabre'] + ')' if n['Reabre'] else ''} · {n['Clasificación']} · "
             f"req. {n['Requisito']} · {n['Responsable hoy']} · compromiso {n['Fecha compromiso'] or '—'}" for n in ncs]
    cuerpo = "\n".join([_saludo(dest), "", red["parrafo"], "", f"Relación ({len(ncs)}; detalle en el adjunto {nombre})"]
                       + filas + ["", "Las no conformidades también quedan registradas en core_auditfinding y "
                                  "core_auditactionplan mediante carga_BD-PIMS-UNSA.sql, después de la revisión del "
                                  "equipo auditor.", ""] + _firma(firmante, cargo_firmante, ctx))
    asunto = f"[{ctx.auditoria}] Derivación de {len(ncs)} no conformidad(es) para acciones correctivas"
    lote["borradores"].append(_borrador(dict(dest, codigos=codigos + reabre), "Acciones Correctivas", asunto, cuerpo,
                                        red))


def preparar_resumen(lote: dict, prm: dict, ctx: Contexto, hoy: date, firmante: str, cargo_firmante: str, modelo: str,
                     llm):
    cargo = prm.get("destinatario") or "Rector"
    dest = ctx.resolver(cargo)
    res = ctx.resultados()
    ncs = [h for h in res["hallazgos"] if h["clas"] == "N"]
    vencidos = [p for p in ctx.planes_abiertos() if p["plazo"] and p["plazo"] < hoy.isoformat()]
    nec = [n for n in _leer_necesidades() if n.get("Auditoría") == ctx.auditoria]
    equipo = ctx.equipo_auditor()
    propia = [e for e in equipo if any(canon_area(e["area"]) == canon_area(x) for x in ctx.areas_auditadas())]
    items = [{"codigo": h["N.°"], "estado": "N", "requisito": h["Requisitos"], "resumen": h["Descripción"][:110]}
             for h in ncs[:6]]
    todos = [h["N.°"] for h in res["hallazgos"]] + [s["codigo"] for s in res["seguimiento"]] + \
            [p["codigo"] for p in vencidos]
    contexto = " · ".join(_cifras(res)) + f" · planes vencidos: {len(vencidos)} · necesidades registradas: {len(nec)}"
    red = _un_parrafo("resumen_direccion", f"{cargo} (alta dirección)", items, todos, contexto, ctx, modelo, llm,
                     principales=[h["N.°"] for h in ncs])
    d = [f"# Resumen ejecutivo para la dirección — {ctx.auditoria}", "",
         "> Insumo para la revisión por la dirección (ISO/IEC 27701:2025 9.3). Preparado por el asistente del auditor "
         "con los datos de la auditoría; DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.", "", "## Conclusión", "",
         red["parrafo"], "", "## Datos de la auditoría", ""] + _datos_plan(ctx) + \
        ["", "## Resultados", ""] + _cifras(res) + ["", "## No conformidades", "",
                                                    "| Hallazgo | Requisito | Responsable | Fecha compromiso |",
                                                    "|---|---|---|---|"]
    d += [f"| {h['N.°']} | {h['Requisitos']} | {res['planes'].get(h['N.°'], {}).get('Responsable', '—')} | "
          f"{res['planes'].get(h['N.°'], {}).get('Fecha compromiso', '—')} |" for h in ncs]
    d += ["", "## Seguimiento de auditorías anteriores", "", "| Hallazgo | Resultado | Reabierto como |", "|---|---|---|"]
    d += [f"| {s['codigo']} | {s['resultado']} | {s['reapertura'] or '—'} |" for s in res["seguimiento"]]
    if vencidos:
        d += ["", "## Planes de acción vencidos", ""] + [f"- {p['codigo']} · {p['responsable']} · venció el "
                                                         f"{p['plazo']} · avance {p['avance']} %" for p in vencidos]
    if nec:
        d += ["", "## Necesidades informadas por las áreas", ""] + [
            f"- {n['Cargo']} ({n['Hallazgos']}): {n['Necesidad (respuesta del implicado)'][:160]} → {n['Derivar a']}"
            for n in nec]
    decisiones = [("Aprobar el plan de acción de la no conformidad y su plazo." if len(ncs) == 1 else
                   f"Aprobar los planes de acción de las {len(ncs)} no conformidades y sus plazos.")]
    if nec:
        decisiones.append(f"Asignar los recursos y apoyos de {_n(len(nec), 'la necesidad informada', 'las necesidades informadas')} "
                          "por las áreas.")
    if vencidos:
        decisiones.append("Pedir la regularización " + ("del plan de acción vencido." if len(vencidos) == 1 else
                                            f"de los {len(vencidos)} planes de acción vencidos."))
    if propia:
        decisiones.append("Asegurar la imparcialidad del equipo auditor: " + "; ".join(
            f"{e['rol']} ({e['cargo']}) audita su propia unidad" for e in propia) + " (ISO/IEC 27701:2025 9.2.2).")
    decisiones.append("Considerar estos resultados en la revisión por la dirección (ISO/IEC 27701:2025 9.3).")
    d += ["", "## Decisiones que se solicitan a la dirección", ""] + [f"{k}. {x}" for k, x in enumerate(decisiones, 1)]
    nombre = f"resumen_direccion_{ctx.auditoria}.md"
    lote["documento"], lote["documento_nombre"] = "\n".join(d) + "\n", nombre
    lote["archivos"], lote["adjuntar"] = {nombre: lote["documento"]}, [nombre]
    if not dest:
        lote["sin_resolver"] = [{"codigo": "—", "responsable": cargo, "estado": "destinatario del resumen"}]
        return
    cuerpo = "\n".join([_saludo(dest), "", red["parrafo"], "", "Cifras principales"] + _cifras(res) +
                       ["", "Decisiones que se solicitan a la dirección"] +
                       [f"{k}. {x}" for k, x in enumerate(decisiones, 1)] +
                       ["", f"Se adjunta el resumen completo ({nombre}).", ""] + _firma(firmante, cargo_firmante, ctx))
    lote["borradores"].append(_borrador(dict(dest, codigos=todos), "Dirección",
                                        f"[{ctx.auditoria}] Resumen ejecutivo de la auditoría para la dirección",
                                        cuerpo, red))


def canon_area(t: str) -> str:
    from agente.asistente_datos import canon
    return canon(t)


def revisar_equipo(ctx: Contexto) -> tuple[str, list[str]]:
    """Competencia (registro de auditores SIM-PIMS-18 y capacitaciones de core_training*) e imparcialidad
    (¿audita su propia unidad?)."""
    from agente.asistente_datos import leer_registro_auditores
    equipo, areas = ctx.equipo_auditor(), ctx.areas_auditadas()
    if not equipo:
        return "No se encontró el equipo auditor de esta auditoría en la BD-PIMS-UNSA.", []
    registro, fuente = leer_registro_auditores()
    l = [f"# Revisión del equipo auditor — {ctx.auditoria}", "",
         "> Criterios: competencia de los auditores (ISO 19011:2026, cl. 7; ISO/IEC 27701:2025 7.2) y objetividad e "
         "imparcialidad del proceso de auditoría (ISO/IEC 27701:2025 9.2.2). Datos: core_audit, core_userprofile, "
         f"core_training* y el registro de auditores calificados ({fuente}). DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.", "",
         f"| Rol | Cargo | Unidad | ¿Audita su propia unidad? | ¿En el registro de auditores ({fuente})? | "
         "Formación y capacitaciones | Observación |",
         "|---|---|---|---|---|---|---|"]
    propuestas = []
    for e in equipo:
        propia = any(canon_area(e["area"]) == canon_area(a) for a in areas)
        reg = next((r for r in registro if r["activo"] and canon_area(r["cargo"]) == canon_area(e["cargo"])), None)
        rel = [c for c in e["capacitaciones"] if re.search(r"auditor|19011|27701", c, re.I)]
        obs = []
        if registro and not reg:
            obs.append("no figura como auditor habilitado en el registro")
        if propia:
            obs.append("no debe auditar los procesos de su propia unidad")
            propuestas.append(f"Reasignar la verificación de los procesos de «{e['area']}» a un auditor de otra unidad "
                              f"({e['rol']}).")
        if not rel and not reg:
            obs.append("sin capacitación registrada en auditoría (ISO 19011) ni en ISO/IEC 27701:2025")
            propuestas.append(f"Derivar a Capacitación: formación en auditoría interna e ISO/IEC 27701:2025 para "
                              f"{e['cargo']}.")
        formacion = "; ".join(([reg["formacion"]] if reg else []) + e["capacitaciones"]) or "—"
        l.append(f"| {e['rol']} | {e['cargo']} | {e['area']} | {'**Sí**' if propia else 'No'} | "
                 f"{reg['codigo'] + ' (' + reg['rol'] + ')' if reg else ('**No**' if registro else '—')} | {formacion} | "
                 f"{'; '.join(obs) or 'sin observaciones'} |")
    en_equipo = {canon_area(e["cargo"]) for e in equipo}
    libres = [r for r in registro if r["activo"] and canon_area(r["cargo"]) not in en_equipo
              and not any(canon_area(r["unidad"]) == canon_area(a) for a in areas)]
    if libres and propuestas:  # hay algo que corregir y auditores habilitados que no son de las áreas auditadas
        propuestas.append("Auditores habilitados disponibles en el registro: " + "; ".join(
            f"{r['codigo']} {r['rol'].lower()} ({r['cargo']}, {r['experiencia']})" for r in libres) + ".")
    l += ["", "## Propuestas", ""] + ([f"{k}. {x}" for k, x in enumerate(propuestas, 1)] or ["Ninguna."])
    l += ["", "El equipo auditor y el responsable del programa de auditoría deciden; el asistente solo señala lo que "
          "muestran los registros."]
    return "\n".join(l) + "\n", []


def _texto_propio(texto: str) -> str:
    """Quita la parte citada de una respuesta de correo (líneas «>» y lo que sigue a «… escribió:»)."""
    out = []
    for linea in texto.splitlines():
        if linea.startswith(">") or re.match(r"^(El|On) .+(escribió|wrote):\s*$", linea.strip()):
            break
        out.append(linea)
    return "\n".join(out).strip()


def revisar_respuestas(ctx: Contexto, registro: str) -> tuple[str, list[str]]:
    """Fase 3: lee en Mailpit las respuestas al equipo auditor y registra las necesidades (sin IA)."""
    try:
        mensajes = correo.leer_mailpit()
    except Exception as e:  # Mailpit apagado o no configurado
        return "", [f"No se pudo leer la bandeja de Mailpit: {e}"]
    ya = {n.get("Origen") for n in _leer_necesidades()}
    imp = {p["user_id"]: p for p in ctx.implicados()["personas"]}
    l = [f"# Respuestas recibidas — {ctx.auditoria}", "",
         f"> Bandeja simulada (Mailpit) de {correo.REMITENTE}. Las necesidades se clasifican sin IA y quedan como "
         "propuesta de derivación (Acciones Correctivas o Capacitación).", "",
         "| Remitente | Hallazgos | Necesidad | Derivar a | Registro |", "|---|---|---|---|---|"]
    nuevas = 0
    for m in sorted(mensajes, key=lambda m: m["fecha"]):
        p = ctx.persona_por_correo(m["de"])
        texto = _texto_propio(m["texto"]) or m["texto"].strip()
        if not p:
            l.append(f"| {m['de']} (no identificado) | — | {texto[:120]} | — | no registrado |")
            continue
        propios = imp.get(p["user_id"], {}).get("codigos", [])
        cods = [c for c in dict.fromkeys(RE_HAL.findall(m["asunto"] + " " + texto)) if c in propios]
        if not cods:
            cods = [i["codigo"] for i in imp.get(p["user_id"], {}).get("items", []) if i["grupo"] == "G1"][:3]
        if m["id"] in ya:
            estado, deriv = "ya registrada", "—"
        else:
            fila = registrar_necesidad(ctx.auditoria, cods, p["cargo"], texto, registro, origen=m["id"])
            estado, deriv = "registrada", fila["Derivar a"]
            nuevas += 1
        l.append(f"| {p['cargo']} | {', '.join(cods) or '—'} | {' '.join(texto.split())[:160]} | {deriv} | {estado} |")
    if len(l) == 6:
        l.append("| — | — | No hay respuestas en la bandeja. | — | — |")
    return "\n".join(l) + "\n", [f"{nuevas} necesidad(es) nueva(s) registradas en {ARCH_NECESIDADES}."]


def _reaperturas(ctx: Contexto, codigos: list[str]) -> set[str]:
    """Códigos que pueden aparecer junto a los de la persona: los que reabren o son reabiertos por ellos."""
    out = set()
    for i in ctx.items():
        if i["codigo"] in codigos and i.get("reapertura"):
            out |= set(RE_HAL.findall(i["reapertura"]))
    return out


def guia_entrevistas(ctx: Contexto, cargos: list[str] | None, modelo: str, llm=None) -> tuple[str, list[str]]:
    personas = ctx.implicados()["personas"]
    if cargos:
        ids = {r["user_id"] for r in (ctx.resolver(c) for c in cargos) if r}
        personas = [p for p in personas if p["user_id"] in ids]
    for p in personas:
        p["dudosos"] = ctx.dudosos_de(p["user_id"])
    avisos, propuestas = [], {}
    if llm is not None and personas:
        datos = [{"id": str(p["user_id"]), "cargo": p["cargo"],
                  "hallazgos": [{k: i[k] for k in ("codigo", "estado", "requisito", "resumen")} for i in p["items"][:8]],
                  "dudosos": p["dudosos"]} for p in personas]
        r = llm.generar(plantilla("entrevista")["rafa"], json.dumps(datos, ensure_ascii=False), modelo,
                        temperatura=0.4, esquema_json=ESQ_GUIAS)
        try:
            propuestas = {g["id"]: g["preguntas"] for g in json.loads(r["texto"])["guias"]} if "error" not in r else {}
        except (ValueError, KeyError, TypeError):
            propuestas = {}
        if not propuestas:
            avisos.append("El modelo no propuso preguntas; se usaron las preguntas de respaldo.")
    nombres = ctx.nombres()
    l = [f"# Guía de entrevistas — {ctx.auditoria}", "",
         "> Preparada por el asistente del auditor. Preguntas abiertas para obtener evidencia (ISO 19011 6.4.7); el "
         "auditor las adapta. DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.", ""]
    for p in personas:
        permitidos = set(p["codigos"]) | {d["codigo"] for d in p["dudosos"]}
        preguntas = [q for q in propuestas.get(str(p["user_id"]), [])
                     if not (set(RE_HAL.findall(q)) - permitidos) and not menciona_persona(q, nombres)]
        origen = "modelo" if preguntas else "respaldo"
        if not preguntas:
            preguntas = [f"[{i['codigo']}] ¿Cómo verifica su área que se atiende lo observado («{i['resumen'][:90]}»)? "
                         "¿Qué registro o documento lo demuestra?" for i in p["items"][:4]]
            preguntas += [f"[{d['codigo']}] Muéstreme la información documentada que respalda «{d['resumen'][:80]}»."
                          for d in p["dudosos"][:2]]
        l += [f"## {p['cargo']} — {NOMBRE_GRUPO[p['grupo']]}", "",
              f"Hallazgos: {', '.join(p['codigos']) or '—'} · Requisitos dudosos: "
              f"{', '.join(d['codigo'] for d in p['dudosos']) or '—'} · Preguntas: {origen}", ""]
        l += [f"{k}. {q}" for k, q in enumerate(preguntas, 1)] + [""]
    return "\n".join(l), avisos


def responder(pregunta: str, ctx: Contexto, hoy: date, modelo: str, llm=None) -> tuple[str, list[str]]:
    if llm is None:
        return ("Las consultas necesitan Gemini. Sin IA, revise las pestañas de la ejecución o pida «recordar "
                "planes» o «pedir evidencia», que se resuelven con datos.", [])
    instr = ("Eres el asistente del equipo auditor. Responde en español, en 2 a 6 frases, solo con los datos que se te "
             "dan; cita los códigos (HAL-…, AUD-…, requisitos) y cargos, nunca nombres de personas. Si piden una "
             "lista (acciones, auditorías), preséntala como tabla Markdown breve. Si preguntan por el responsable "
             "«confirmado», distingue el origen del plan: los de la BD-PIMS-UNSA están confirmados; los propuestos "
             "por el agente en esta ejecución todavía no. Si preguntan cuántas auditorías hay (o «en el alcance»), da "
             "primero el número de auditorías registradas en la BD (internas y externas, con su lista) y después "
             "cuál es la seleccionada. Los niveles de riesgo van de menor a mayor: bajo, medio, alto, extremo; si "
             "piden riesgos «altos», incluye también los extremos e indica el nivel de cada uno. Si los datos no "
             "alcanzan para responder, dilo.")
    datos = ctx.bloque_consulta(hoy)
    r = llm.generar(instr, [datos, f"Pregunta del auditor: {pregunta}"], modelo)
    if "error" in r:
        from conexion.gemini import mensaje_error
        return mensaje_error(r["error"]), []
    texto = r["texto"].strip()
    existentes = {i["codigo"] for i in ctx.items()} | {p["codigo"] for p in ctx.planes_abiertos()} | \
        set(RE_HAL.findall(datos))
    inventados = sorted(set(RE_HAL.findall(texto)) - existentes) + codigos_mal_escritos(texto)
    avisos = [f"La respuesta menciona códigos que no existen en los datos: {', '.join(inventados)}."] \
        if inventados else []
    return texto, avisos


# ---------------------------------------------------------------- lote, aprobación y bitácora

def guardar_lote(lote: dict, base: Path | None = None) -> Path:
    carpeta = (base or DIR_SALIDA) / f"{datetime.now().strftime('%Y%m%d-%H%M%S')}_{lote['accion'] or 'sin_accion'}"
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "lote.json").write_text(json.dumps(lote, ensure_ascii=False, indent=2), encoding="utf-8")
    if lote.get("documento"):
        (carpeta / (lote.get("documento_nombre") or "documento.md")).write_text(lote["documento"], encoding="utf-8")
    for nombre, contenido in (lote.get("archivos") or {}).items():
        (carpeta / nombre).write_text(contenido, encoding="utf-8")
    if lote.get("ics"):
        (carpeta / "citacion.ics").write_text(lote["ics"], encoding="utf-8")
    bitacora(carpeta, "lote preparado", {"accion": lote["accion"], "borradores": len(lote["borradores"]),
                                         "sin_resolver": len(lote["sin_resolver"]), "modelo": lote["modelo"]})
    return carpeta


def bitacora(carpeta: Path, evento: str, detalle: dict):
    ruta = carpeta / "bitacora.json"
    datos = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []
    datos.append({"momento": datetime.now().isoformat(timespec="seconds"), "evento": evento, **detalle})
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")


def aprobar(carpeta: Path, ids: list[str], aprobado_por: str, ediciones: dict | None = None) -> dict:
    """Envía (simulado) solo los borradores aprobados. `ediciones`: {id: {"asunto", "cuerpo"}} hechas por el auditor."""
    if not aprobado_por.strip():
        raise ValueError("Falta quién aprueba.")
    lote = json.loads((carpeta / "lote.json").read_text(encoding="utf-8"))
    ediciones = ediciones or {}
    mensajes, guardados, bloqueados = [], [], []
    adjuntos = [(n, (carpeta / n).read_bytes()) for n in lote.get("adjuntar", []) if (carpeta / n).exists()]
    for b in lote["borradores"]:
        if b["id"] not in ids or b["estado"] != "borrador":
            continue
        if b["id"] in ediciones:
            b["asunto"] = ediciones[b["id"]].get("asunto", b["asunto"])
            b["cuerpo"] = ediciones[b["id"]].get("cuerpo", b["cuerpo"])
            b["editado_por_auditor"] = True
        try:
            m = correo.construir(b["para"], b["nombre"], b["asunto"], b["cuerpo"], lote["firmante"]["nombre"],
                                 lote.get("ics"), adjuntos)
        except correo.DestinatarioNoPermitido as e:
            b["estado"] = "bloqueado"
            bloqueados.append(str(e))
            continue
        nombre = f"{b['id']}_{re.sub(r'[^A-Za-z0-9]+', '_', b['cargo'])[:40]}"
        guardados.append(correo.guardar_eml(m, carpeta / "enviados", nombre).name)
        mensajes.append(m)
        b["estado"] = "aprobado"
        b["aprobado"] = datetime.now().isoformat(timespec="seconds")
    smtp, error_smtp = 0, None
    if mensajes and correo.smtp_disponible():
        try:
            smtp = correo.enviar_smtp(mensajes)
        except Exception as e:  # el .eml ya quedó guardado; el envío local se puede repetir
            error_smtp = str(e)
    for b in lote["borradores"]:
        if b["estado"] == "aprobado" and smtp:
            b["estado"] = "enviado (Mailpit)"
    (carpeta / "lote.json").write_text(json.dumps(lote, ensure_ascii=False, indent=2), encoding="utf-8")
    bitacora(carpeta, "aprobación", {"aprobado_por": aprobado_por, "aprobados": len(guardados),
                                     "editados": sorted(set(ediciones) & set(ids)), "smtp": smtp,
                                     "error_smtp": error_smtp, "bloqueados": bloqueados})
    return {"guardados": guardados, "smtp": smtp, "error_smtp": error_smtp, "bloqueados": bloqueados,
            "carpeta": carpeta}


ARCH_NECESIDADES = "necesidades_derivadas.csv"
CAMPOS_NEC = ["Fecha", "Auditoría", "Hallazgos", "Cargo", "Necesidad (respuesta del implicado)", "Categorías",
              "Derivar a", "Estado", "Registró", "Origen"]


def _leer_necesidades(base: Path | None = None) -> list[dict]:
    ruta = (base or DIR_SALIDA) / ARCH_NECESIDADES
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def registrar_necesidad(auditoria: str, hallazgos: list[str], cargo: str, texto: str, registro: str,
                        base: Path | None = None, origen: str = "pegada por el auditor") -> dict:
    """Respuesta de un implicado a «¿qué necesita para cumplir?». Se clasifica sin IA y queda como propuesta de
    derivación: ACC (plan de acción, core_auditactionplan) o CAP (core_training*). El Agente de Auditoría no escribe
    en las tablas de otros agentes."""
    cats = clasificar_necesidad(texto)
    fila = {"Fecha": datetime.now().isoformat(timespec="minutes"), "Auditoría": auditoria,
            "Hallazgos": ", ".join(hallazgos), "Cargo": cargo, "Necesidad (respuesta del implicado)": texto.strip(),
            "Categorías": ", ".join(c["categoria"] for c in cats),
            "Derivar a": " / ".join(sorted({c["destino"] for c in cats})),
            "Estado": "propuesta (la revisa el auditor)", "Registró": registro, "Origen": origen}
    base = base or DIR_SALIDA
    base.mkdir(parents=True, exist_ok=True)
    filas = _leer_necesidades(base) + [fila]  # se reescribe entero: así se agregan columnas nuevas sin desalinear
    with (base / ARCH_NECESIDADES).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS_NEC, restval="")
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in CAMPOS_NEC} for r in filas)
    return fila


# ---------------------------------------------------------------- CLI

def main():
    ap = argparse.ArgumentParser(description="Asistente del auditor (v0.6)")
    ap.add_argument("ejecucion", help="Carpeta de una ejecución del agente (resultados_agente/…)")
    ap.add_argument("instruccion")
    ap.add_argument("--firmante", required=True, help="Nombre de quien usa el asistente (firma los correos)")
    ap.add_argument("--cargo-firmante", default="Equipo auditor")
    ap.add_argument("--modelo", default=None, help="desarrollo, final o un identificador")
    ap.add_argument("--seco", action="store_true", help="Sin Gemini: reglas y textos de respaldo")
    ap.add_argument("--hoy", default=None, help="Fecha de referencia AAAA-MM-DD (para pruebas)")
    ap.add_argument("--aprobar-todo", action="store_true", help="Aprueba todos los borradores (solo para pruebas)")
    a = ap.parse_args()
    hoy = date.fromisoformat(a.hoy) if a.hoy else date.today()
    modelo = MODELOS.get(a.modelo, a.modelo) if a.modelo else MODELO_ACTIVO
    llm = None if a.seco else Gemini()
    ctx = Contexto(Path(a.ejecucion))
    it = interpretar(a.instruccion, ctx, hoy, modelo, llm)
    print(f"Entendí ({it['origen']}): {it['accion']} {json.dumps(it['params'], ensure_ascii=False)}")
    for av in it["avisos"]:
        print("  ⚠", av)
    if not it["accion"] or it["faltan"]:
        print(it["texto"])
        return
    lote = preparar(it, ctx, hoy, a.firmante, a.cargo_firmante, modelo, llm)
    carpeta = guardar_lote(lote)
    for b in lote["borradores"]:
        print(f"  [{b['grupo']}] {b['cargo']} <{b['para']}> · {len(b['codigos'])} código(s) · {b['origen_texto']}"
              + ("".join(f"\n      ⚠ {x}" for x in b["avisos"])))
    for s in lote["sin_resolver"]:
        print(f"  ? Sin resolver: {s.get('codigo')} — responsable registrado «{s.get('responsable')}»")
    if lote["respuesta"]:
        print(lote["respuesta"])
    for av in lote["avisos"]:
        print("  ⚠", av)
    if lote["documento"]:
        print(f"  Documento: {carpeta / (lote['documento_nombre'] or 'documento.md')}")
    print(f"Lote: {carpeta}")
    if a.aprobar_todo and lote["borradores"]:
        r = aprobar(carpeta, [b["id"] for b in lote["borradores"]], a.firmante)
        print(f"Aprobados: {len(r['guardados'])} .eml · Mailpit: {r['smtp']}"
              + (f" · error SMTP: {r['error_smtp']}" if r["error_smtp"] else ""))


if __name__ == "__main__":
    main()
