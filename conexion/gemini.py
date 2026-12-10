"""Conexión con la API de Gemini. No contiene lógica de la Skill.

La clave se lee de GEMINI_API_KEY y nunca se imprime ni se guarda.
"""

import re
import time

from google import genai
from google.genai import errors, types

ESPERAS_503 = [30, 60, 120]  # segundos entre reintentos ante "503 UNAVAILABLE"


REINTENTOS_429_MINUTO = 2  # el límite por minuto se libera solo; la cuota diaria no
RE_REINTENTO = re.compile(r"retry in ([\d.]+)\s*s", re.I)


def espera_429(e) -> float | None:
    """Segundos a esperar si el 429 es por el límite POR MINUTO (tokens o solicitudes); None si es diario u otro."""
    texto = f"{e.message or ''} {getattr(e, 'details', '') or ''}"
    if e.code != 429 or re.search(r"per ?day|PerDay", texto, re.I):
        return None
    if not re.search(r"per ?minute|PerMinute", texto, re.I):
        return None
    m = RE_REINTENTO.search(texto)
    return min(float(m.group(1)) + 2, 75) if m else 60


def _llamar(client, modelo: str, contenido, config, dormir=time.sleep) -> tuple:
    """generate_content con reintentos ante 503 (saturación) y ante 429 por el límite por minuto, esperando lo que
    indica Google. Una cuota diaria agotada no se reintenta. Devuelve (respuesta, intentos, error)."""
    intentos, esperas_503, quedan_429 = [], list(ESPERAS_503), REINTENTOS_429_MINUTO
    while True:
        try:
            return client.models.generate_content(model=modelo, contents=contenido, config=config), intentos, None
        except errors.APIError as e:
            intentos.append(f"{e.code} {e.status}")
            espera = None
            if e.code == 503 and esperas_503:
                espera = esperas_503.pop(0)
            elif e.code == 429 and quedan_429 and espera_429(e) is not None:
                espera, quedan_429 = espera_429(e), quedan_429 - 1
            if espera is None:
                return None, intentos, f"{e.code} {e.status} - {e.message}"
            dormir(espera)


def mensaje_error(error: str) -> str:
    """Texto para la persona usuaria (en español) a partir del error técnico de la API."""
    if error.startswith("429"):
        if re.search(r"per ?day|PerDay", error, re.I):
            return ("Se agotó la cuota diaria gratuita de Gemini para este modelo. Pruebe con otro modelo del selector "
                    "o mañana. Las secciones con resultados guardados siguen funcionando sin IA.")
        return ("Gemini alcanzó su límite gratuito por minuto y no respondió tras esperar. Espere un minuto y vuelva "
                "a preguntar. Las secciones con resultados guardados siguen funcionando sin IA.")
    if error.startswith("503"):
        return "El servicio de Gemini está saturado en este momento. Intente de nuevo en unos minutos."
    if error.startswith(("401", "403")) or "API key" in error:
        return "La clave de Gemini no es válida o no tiene permiso. Revise GEMINI_API_KEY."
    return f"Gemini devolvió un error: {error[:200]}"


def _uso(r) -> dict:
    u = r.usage_metadata
    return {"entrada": u.prompt_token_count, "salida": u.candidates_token_count,
            "razonamiento": u.thoughts_token_count, "total": u.total_token_count}


def generar(instrucciones: str, contenido: str | list[str], modelo: str,
            temperatura: float | None = None, esquema_json: dict | None = None) -> dict:
    """Una única llamada a generate_content. `contenido` puede ser una lista de bloques
    (p. ej., conocimiento y documento), que se envían como partes separadas del mismo mensaje.
    Opcionales (agente v0.4): `temperatura` y `esquema_json` (la respuesta llega como JSON con ese esquema).
    Sin ellos, la llamada es igual que antes (SK-01 y el chat no los usan).
    Devuelve texto, motivo de fin y uso de tokens."""
    client = genai.Client()

    limite_salida = client.models.get(model=modelo).output_token_limit
    extra = {}
    if temperatura is not None:
        extra["temperature"] = temperatura
    if esquema_json is not None:
        extra |= {"response_mime_type": "application/json", "response_json_schema": esquema_json}
    config = types.GenerateContentConfig(
        system_instruction=instrucciones,
        max_output_tokens=limite_salida,
        **extra,
    )
    r, intentos, error = _llamar(client, modelo, contenido, config)
    if error:
        return {"error": error, "modelo": modelo, "intentos_fallidos": intentos}

    cand = r.candidates[0] if r.candidates else None
    return {
        "modelo": modelo,
        "intentos_fallidos": intentos,
        "texto": r.text or "",
        "finish_reason": cand.finish_reason.name if cand and cand.finish_reason else None,
        "max_output_tokens": limite_salida,
        "uso": _uso(r),
    }


def generar_con_herramientas(instrucciones: str, contenido: str | list[str], modelo: str,
                             herramientas: list[dict]) -> dict:
    """Function calling (asistente v0.6): el modelo elige una herramienta y sus argumentos, o responde con texto
    (p. ej., para preguntar un dato que falta). Las herramientas NO se ejecutan aquí: el programa las ejecuta.
    `herramientas`: [{"name", "description", "parameters": <JSON Schema>}].
    Devuelve {"llamadas": [{"nombre", "args"}], "texto", "uso", ...} o {"error": ...}."""
    client = genai.Client()
    decl = [types.FunctionDeclaration(name=h["name"], description=h["description"],
                                      parameters_json_schema=h["parameters"]) for h in herramientas]
    config = types.GenerateContentConfig(
        system_instruction=instrucciones,
        tools=[types.Tool(function_declarations=decl)],
        tool_config=types.ToolConfig(function_calling_config=types.FunctionCallingConfig(mode="AUTO")),
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )
    r, intentos, error = _llamar(client, modelo, contenido, config)
    if error:
        return {"error": error, "modelo": modelo, "intentos_fallidos": intentos}
    llamadas = [{"nombre": fc.name, "args": dict(fc.args or {})} for fc in (r.function_calls or [])]
    texto = ""
    cand = r.candidates[0] if r.candidates else None
    if cand and cand.content and cand.content.parts:
        texto = "".join(p.text for p in cand.content.parts if getattr(p, "text", None))
    return {"modelo": modelo, "intentos_fallidos": intentos, "llamadas": llamadas, "texto": texto,
            "finish_reason": cand.finish_reason.name if cand and cand.finish_reason else None, "uso": _uso(r)}
