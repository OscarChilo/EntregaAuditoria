"""Pruebas sin red del asistente del auditor v0.6 (respuestas falsas de Gemini; no gasta cuota).

Uso, desde la raíz del repositorio:  .venv/Scripts/python.exe -X utf8 pruebas/prueba_asistente.py
Usa la ejecución 9 (resultados_agente/ejecucion9_…) y la BD-PIMS-UNSA. Los lotes de prueba van a carpetas temporales.
"""
import json
import sys
import tempfile
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
from agente import asistente as A  # noqa: E402
from agente.asistente_datos import Contexto  # noqa: E402

EJ = RAIZ / "resultados_agente" / "ejecucion9_20261202-222400_AUD-2026-001"
HOY = date(2026, 12, 9)
ok = fallas = 0


def check(cond, msg):
    global ok, fallas
    if cond:
        ok += 1
    else:
        fallas += 1
        print("FALLA:", msg)


class Falso:
    def __init__(self, llamada=None, parrafos=None, error=False, texto=""):
        self.llamada, self.parrafos, self.error, self.texto = llamada, parrafos or {}, error, texto
        self.enviado = []

    def herramientas(self, instr, contenido, modelo, herr):
        self.enviado.append(contenido)
        if self.error:
            return {"error": "503 UNAVAILABLE - demo"}
        return {"llamadas": [self.llamada] if self.llamada else [], "texto": self.texto, "uso": None}

    def generar(self, instr, contenido, modelo, temperatura=None, esquema_json=None):
        self.enviado.append(contenido)
        datos = json.loads(contenido.split("Personas (JSON):\n", 1)[1]) if "Personas (JSON)" in contenido else []
        return {"texto": json.dumps({"parrafos": [{"id": d["id"], "parrafo": self.parrafos.get(d["cargo"], self.parrafos.get("*", ""))}
                                                  for d in datos]})}


ctx = Contexto(EJ)
BUENO = ("Le escribimos porque la auditoría identificó que varias situaciones de su área no cumplen los requisitos "
         "de ISO/IEC 27701:2025 y que algunas acciones anteriores no lograron el efecto esperado. Estos hallazgos pasan "
         "al plan de acciones correctivas. Queremos revisarlos con usted, entender las causas y conocer qué necesita su "
         "unidad para resolverlos con el apoyo del equipo auditor.")
MALO = BUENO + " Revise también HAL-2026-021 antes del 2026-12-10."

# 1. Interpretación por el modelo (function calling) + párrafos con uno inválido
f = Falso(llamada={"nombre": "citar_implicados", "args": {"fecha": "2026-12-10", "hora": "10:00",
                                                           "lugar": "Oficina de Gestión de la Calidad"}},
          parrafos={"*": BUENO, "Jefe de la OTI": MALO})
it = A.interpretar("Cita a los implicados mañana a las 10 en la Oficina de Gestión de la Calidad", ctx, HOY, "m", f)
check(it["accion"] == "citar_implicados" and it["origen"] == "modelo" and not it["faltan"], f"interpretación {it}")
check(not it["avisos"], f"no debería haber avisos de procedencia: {it['avisos']}")
lote = A.preparar(it, ctx, HOY, "Ana Prueba", "Auditora interna", "m", f)
por = {b["cargo"]: b for b in lote["borradores"]}
check(len(lote["borradores"]) == 12, f"12 borradores (8 + 4 dueños de proceso de HAL-2026-020), hay {len(lote['borradores'])}")
check(por["Jefe de la OTI"]["origen_texto"].startswith("plantilla") and por["Jefe de la OTI"]["avisos"],
      "el párrafo inválido (código ajeno y fecha) debe reemplazarse por el respaldo")
check(por["Rectora"]["origen_texto"].startswith("modelo"), "el párrafo válido se usa")
check(por["Jefa de la Oficina de Gestión de la Calidad"]["grupo"] == "G1", "HAL-2025-003 NO EFICAZ -> G1")
check(por["Director de Servicios Académicos"]["grupo"] == "G2", "O -> G2")
opdp = next(b for b in lote["borradores"] if b["cargo"].startswith("Jefa de la OPDP"))
check("reconocimiento" in opdp["cuerpo"] and "HAL-2025-002" in opdp["cuerpo"], "OPDP reconoce HAL-2025-002 EFICAZ")
check("HAL-2026-003" not in opdp["cuerpo"], "OPDP no ve el hallazgo de RR. HH.")
check(all("¿qué necesita" in b["cuerpo"].lower() or "qué necesita su unidad" in b["cuerpo"] for b in lote["borradores"]
          if b["grupo"] == "G1"), "G1 pregunta qué necesitan")
enviado = " ".join(str(x) for x in f.enviado)
check(not any(n in enviado for n in ctx.nombres() if " " in n) and "@" not in enviado,
      "a Gemini no se envían nombres ni correos")
check(not lote["sin_resolver"], "sin responsables por resolver (CPSI desde SIM-PIMS-15; dueños de proceso expandidos)")
check(por["Directora de Admisión"]["grupo"] == "G2" and "HAL-2026-020" in por["Directora de Admisión"]["cuerpo"],
      "HAL-2026-020 llega a cada dueño de proceso")

# 2. Aprobación selectiva, edición y lista blanca
with tempfile.TemporaryDirectory() as tmp:
    carpeta = A.guardar_lote(lote, Path(tmp))
    ids = [por["Rectora"]["id"], por["Jefe de la OTI"]["id"]]
    r = A.aprobar(carpeta, ids, "Ana Prueba", {por["Rectora"]["id"]: {"cuerpo": por["Rectora"]["cuerpo"] + "\nPD."}})
    check(len(r["guardados"]) == 2, f"2 .eml, hay {r['guardados']}")
    l2 = json.loads((carpeta / "lote.json").read_text(encoding="utf-8"))
    check(sum(b["estado"] == "aprobado" for b in l2["borradores"]) == 2, "solo 2 aprobados")
    eml = (carpeta / "enviados" / r["guardados"][0]).read_text(encoding="utf-8", errors="replace")
    check("text/calendar" in eml, "la citación lleva .ics")
    # destinatario externo bloqueado
    l2["borradores"][0]["para"] = "alguien@gmail.com"
    l2["borradores"][0]["estado"] = "borrador"
    (carpeta / "lote.json").write_text(json.dumps(l2), encoding="utf-8")
    r2 = A.aprobar(carpeta, [l2["borradores"][0]["id"]], "Ana Prueba")
    check(r2["bloqueados"] and not r2["guardados"], "dominio externo bloqueado")
    bit = json.loads((carpeta / "bitacora.json").read_text(encoding="utf-8"))
    check([b["evento"] for b in bit] == ["lote preparado", "aprobación", "aprobación"], "bitácora")
    try:
        A.aprobar(carpeta, ids, "  ")
        check(False, "aprobar sin nombre debe fallar")
    except ValueError:
        check(True, "")
    # necesidades
    fila = A.registrar_necesidad("AUD-2026-001", ["HAL-2026-003"], "Jefe de la Unidad de Recursos Humanos",
                                 "Necesitamos un curso para el personal y una prórroga del plazo", "Ana", Path(tmp))
    check("Capacitación" in fila["Derivar a"] and "Acciones Correctivas" in fila["Derivar a"], f"derivación {fila}")

# 3. Gemini caído -> reglas; datos faltantes -> pregunta; instrucción indebida -> sin herramienta
it = A.interpretar("Cita a los implicados mañana a las 9 am en la Sala de Reuniones", ctx, HOY, "m", Falso(error=True))
check(it["origen"] == "reglas" and it["params"]["hora"] == "09:00" and it["avisos"], f"respaldo por reglas {it}")
it = A.interpretar("Cita a los implicados mañana", ctx, HOY, "m",
                   Falso(texto="¿A qué hora y en qué lugar será la reunión?"))
check(it["accion"] is None and "hora" in it["texto"], "pregunta lo que falta")
it = A.interpretar("Cita mañana", ctx, HOY, "m", Falso(llamada={"nombre": "citar_implicados",
                                                                 "args": {"fecha": "2026-12-10", "hora": "11:00",
                                                                          "lugar": "Auditorio"}}))
check(len(it["avisos"]) == 2 and it["faltan"] == ["hora", "lugar"] and "hora" in it["texto"],
      f"hora y lugar inventados se descartan y se preguntan: {it}")
nombres = ctx.nombres()
check(not A.menciona_persona("Se revisarán las salas y las torres de datos.", nombres)
      and A.menciona_persona("Coordine con Salas.", nombres)
      and A.menciona_persona("según rosa ficticia mamani", nombres), "detección de nombres")
check(any("saludo" in p for p in A.verificar_parrafo("Estimado Director, " + BUENO, set(), [])), "saludo repetido")
check(any("mal escritos" in p for p in A.verificar_parrafo(BUENO + " Ver HAL-2026-008 y HAL-2034.", {"HAL-2026-008"}, []))
      and not A.verificar_parrafo(BUENO + " Ver HAL-2025-E01.", {"HAL-2025-E01"}, []), "código truncado (visto con Gemini)")
it = A.interpretar("Cita a todos ayer a las 10 en la Oficina X", ctx, HOY, "m",
                   Falso(llamada={"nombre": "citar_implicados", "args": {"fecha": "2026-12-08", "hora": "10:00",
                                                                         "lugar": "Oficina X"}}))
check("fecha" in it["faltan"], "fecha pasada no se acepta")

# 4. Reglas: otros casos
for instr, accion in [("Recuerda los planes vencidos", "recordar_planes"), ("Pide la evidencia que falta", "pedir_evidencia"),
                      ("Prepara las entrevistas de mañana", "preparar_entrevistas"),
                      ("¿Quién es responsable de HAL-2026-017?", "consultar"),
                      ("Cita a los que tienen acciones vencidas mañana a las 10 en la Sala 2", "citar_implicados")]:
    check(A.interpretar_reglas(instr, HOY)["accion"] == accion, f"reglas: {instr}")
check(A.normalizar_hora("3 pm") == "15:00" and A.normalizar_hora("10:30") == "10:30", "horas")
check(A.normalizar_fecha("viernes", HOY) == "2026-12-11", "viernes siguiente")

# 5. Recordatorio, evidencia y entrevistas sin IA
it = A.interpretar("Recuerda los planes por vencer en 60 días", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
juridica = next(b for b in l["borradores"] if "Jurídica" in b["cargo"])
check("VENCIDA" in juridica["cuerpo"] and "HAL-2025-001" in juridica["cuerpo"], "HAL-2025-001 vencida el 2026-11-30")
check(not any("HAL-2025-E02" in b["cuerpo"] for b in l["borradores"]), "E02 reabierta no se recuerda")
it = A.interpretar("Prepara las entrevistas", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
check(l["documento"].count("## ") == 12, "12 guías")

# 6. Asignación manual de un responsable sin resolver
ctx2 = Contexto(EJ, asignaciones={"Secretaría del CPSI": 15})
imp = ctx2.implicados()
check(not imp["sin_resolver"] and any(p["cargo"] == "Director General de Administración" for p in imp["personas"]),
      "la asignación manual del auditor prevalece sobre SIM-PIMS-15")
r = Contexto(EJ).resolver("Secretaría del CPSI")
check(r and r["cargo"].startswith("Jefa de la OPDP") and "SIM-PIMS-15" in r["motivo"], "secretaría del CPSI desde SIM-PIMS-15")

# 7. Felicitación pura (G3): un responsable cuyas únicas acciones fueron eficaces
ctx3 = Contexto(EJ)
ctx3.hallazgos = []
ctx3.seguimiento = [s for s in ctx3.seguimiento if s["Hallazgo"] == "HAL-2025-002"]
it = A.interpretar("Cita a los implicados mañana a las 10 en la Sala 2", ctx3, HOY, "m", None)
l = A.preparar(it, ctx3, HOY, "Ana", "Auditora", "m", None)
check(len(l["borradores"]) == 1 and l["borradores"][0]["grupo"] == "G3", "un correo G3")
c = l["borradores"][0]["cuerpo"]
check("reconocer" in c and "qué necesita" not in c and "Felicitación" not in l["borradores"][0]["asunto"]
      and "reconocimiento" in l["borradores"][0]["asunto"], "texto de felicitación sin advertencia")

# 8. Casos 5–7, 9 y 10 (v0.6): reglas
for instr, accion in [("Convoca la reunión de cierre el lunes a las 9 en la Sala 2", "convocar_reunion"),
                      ("Manda las no conformidades a Acciones Correctivas", "derivar_no_conformidades"),
                      ("Prepárame un resumen para el Rector", "resumen_direccion"),
                      ("Revisa las respuestas de los implicados", "revisar_respuestas"),
                      ("Revisa la competencia del equipo auditor", "revisar_equipo_auditor")]:
    check(A.interpretar_reglas(instr, HOY)["accion"] == accion, f"reglas: {instr}")
it = A.interpretar("Convoca la reunión de cierre el lunes", ctx, HOY, "m", None)
check(set(it["faltan"]) >= {"hora", "lugar"}, "reunión sin hora ni lugar: se pregunta")

# 9. Reunión de cierre: convoca a la Rectora y a los responsables; .ics; acta con la tabla de hallazgos
A.DIR_SALIDA = Path(tempfile.mkdtemp())
it = A.interpretar("Convoca la reunión de cierre el lunes a las 9:00 en la Sala 2", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
cargos = [b["cargo"] for b in l["borradores"]]
check("Rectora" in cargos and "Jefe de la OTI" in cargos, "cierre convoca a Rectora y responsables")
check(not any(s["responsable"] == "Dueños de proceso" for s in l["sin_resolver"]), "colectivo no queda sin resolver")
check(l["ics"] and "6.4.10" in l["borradores"][0]["cuerpo"], "cierre con .ics y agenda 19011 6.4.10")
check(l["documento_nombre"] == "acta_reunion_cierre.md" and "| HAL-2026-001 |" in l["documento"], "acta de cierre")
it = A.interpretar("Convoca la reunión de apertura mañana a las 8:30 en la Sala 2", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
check("Rectora" not in [b["cargo"] for b in l["borradores"]] and "6.4.3" in l["borradores"][0]["cuerpo"],
      "apertura: CPSI y dueños de proceso, agenda 6.4.3")

# 10. Derivación a ACC: un correo al dueño del registro, CSV adjunto, nunca escribe tablas ajenas
it = A.interpretar("Manda las no conformidades a Acciones Correctivas", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
check(len(l["borradores"]) == 1 and "OPDP" in l["borradores"][0]["cargo"], "derivación a la OPDP (SIM-PIMS-14)")
nombre = f"no_conformidades_{ctx.auditoria}.csv"
check(l["adjuntar"] == [nombre] and l["archivos"][nombre].count("\n") == 13, "CSV con 12 no conformidades")
c = A.guardar_lote(l)
r = A.aprobar(c, [l["borradores"][0]["id"]], "Ana")
eml = (c / "enviados" / r["guardados"][0]).read_text(encoding="utf-8", errors="replace")
check("text/csv" in eml and nombre in eml, "el .eml lleva el CSV adjunto")

# 11. Resumen para la dirección: a lo sumo 3 códigos en el párrafo de respaldo; decisión de imparcialidad
it = A.interpretar("Prepárame un resumen para el Rector", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
b = l["borradores"][0]
check(b["cargo"] == "Rectora" and "y 9 más" in b["cuerpo"], "resumen a la Rectora, códigos limitados")
check("audita su propia unidad" in b["cuerpo"] and "1 oportunidad de mejora" in b["cuerpo"], "imparcialidad y plurales")

# 12. Equipo auditor: la OPDP audita su propia unidad
it = A.interpretar("Revisa el equipo auditor", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
check(l["documento"].count("| **Sí** |") == 2 and not l["borradores"], "dos auditores de la OPDP; sin correos")
check(l["documento"].count("no figura como auditor habilitado") == 3 and "AUD-INT-01" in l["documento"]
      and "SIM-PIMS-18" in l["documento"], "registro de auditores: nadie del equipo habilitado; propone AUD-INT-01")
from agente.asistente_datos import leer_registro_auditores  # noqa: E402
reg, _ = leer_registro_auditores()
check([r["codigo"] for r in reg if r["activo"]] == ["AUD-INT-01", "AUD-INT-03"], "registro: 2 auditores activos")

# 13. Fase 3 sin Mailpit: aviso, sin error
import os  # noqa: E402
os.environ.pop("ASISTENTE_SMTP", None)
it = A.interpretar("Revisa las respuestas", ctx, HOY, "m", None)
l = A.preparar(it, ctx, HOY, "Ana", "Auditora", "m", None)
check(any("Mailpit" in a for a in l["avisos"]), "sin Mailpit: aviso")
check(A._texto_propio("Necesito apoyo.\n\nEl mar, 9 dic 2026, X escribió:\n> citado") == "Necesito apoyo.",
      "quita el texto citado")

# 14. Consultas de la exposición: auditorías registradas y responsable confirmado (sin nombres de personas)
datos = ctx.bloque_consulta(HOY)
check("11 en total, 8 internas y 3 externas" in datos and "- AUD-2019-001 | interna" in datos
      and "- AUD-2026-001 | interna" in datos and "en curso" in datos, "consulta: auditorías de la BD con su estado")
check("BD-PIMS-UNSA (confirmado)" in datos and "| propuesta AUD-2026-001 |" in datos,
      "consulta: origen confirmado o propuesto de cada plan")
check("Ficticia" not in datos and "Ficticio" not in datos, "consulta: sin nombres de personas")

# 15. Preguntas no previstas: más datos de la BD (solo cargos) y errores de Gemini comprensibles
check("Auditor líder (cargo): Jefa de la OPDP" in datos and "Equipo auditor (cargos):" in datos,
      "consulta: equipo auditor por cargos")
check("Incidentes registrados en 2026 (core_incident): 7" in datos and "- INC-2026-002 |" in datos,
      "consulta: incidentes del año")
check("Riesgos de privacidad del periodo vigente (core_riskevaluation): 24" in datos and "- R-01 | extremo |" in datos,
      "consulta: riesgos del periodo, de mayor a menor")
check("Seguimiento de hallazgos anteriores" in datos and all(f"- {f['Hallazgo']} | {f['Requisito (edición)']} |" in datos and f"| {f['Resultado']} |" in datos for f in ctx.seguimiento) and ctx.seguimiento, "consulta: seguimiento con motivo y reapertura")
nombres = [n for n in ctx.bd.personas() if n in datos]
check(not nombres, f"consulta: ningún nombre de persona de la BD ({nombres[:2]})")

from google.genai import errors  # noqa: E402
from conexion import gemini as G  # noqa: E402


def err(code, msg, status="RESOURCE_EXHAUSTED"):
    return errors.APIError(code, {"error": {"code": code, "message": msg, "status": status}})


por_minuto = err(429, "Quota exceeded for metric: input_token_count, limit: 250000 PerMinute. Please retry in 12.5s.")
diario = err(429, "Quota exceeded for metric: generate_content_free_tier_requests PerDay. Please retry in 3s.")
check(G.espera_429(por_minuto) == 14.5 and G.espera_429(diario) is None
      and G.espera_429(err(503, "overloaded", "UNAVAILABLE")) is None, "espera_429: solo el límite por minuto")


class Falso:
    def __init__(self, fallos):
        self.fallos, self.models = list(fallos), self

    def generate_content(self, **_):
        if self.fallos:
            raise self.fallos.pop(0)
        return "respuesta"


dormidas = []
r, intentos, e = G._llamar(Falso([por_minuto, por_minuto]), "m", "x", None, dormir=dormidas.append)
check(r == "respuesta" and e is None and dormidas == [14.5, 14.5], "429 por minuto: espera y reintenta (2 veces)")
r, _, e = G._llamar(Falso([por_minuto] * 3), "m", "x", None, dormir=dormidas.append)
check(r is None and e.startswith("429"), "429 por minuto: se rinde tras 2 reintentos")
dormidas.clear()
r, _, e = G._llamar(Falso([diario]), "m", "x", None, dormir=dormidas.append)
check(r is None and not dormidas, "429 diario: no espera")
check("cuota diaria" in G.mensaje_error(e) and "por minuto" in G.mensaje_error("429 RESOURCE_EXHAUSTED - x PerMinute")
      and "saturado" in G.mensaje_error("503 UNAVAILABLE - x") and "GEMINI_API_KEY" in G.mensaje_error("403 X - y"),
      "mensaje_error en español según el caso")
check("Ficha del agente" in open(Path(__file__).resolve().parents[1] / "agente" / "chat_instrucciones.md",
                                 encoding="utf-8").read(), "chat: ficha del agente en las instrucciones")

check("Riesgos de nivel alto o superior (alto + extremo): 6 — R-01 (extremo), R-02 (extremo)" in datos, "consulta: riesgos altos incluye extremos")
from agente import chat as CH  # noqa: E402
rc = CH.resumen_conteos(EJ)
check("Hallazgos propuestos:" in rc and "Sin evidencia" in rc and "calculados sin IA" in rc
      and rc in CH.contexto(EJ)[0], "chat: resumen de conteos sin IA en el contexto")

print(f"OK {ok} · FALLAS {fallas}")
sys.exit(1 if fallas else 0)
