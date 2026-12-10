"""Pruebas del verificador v0.7.1 (citas débiles, resultado ajustado y coherencia del seguimiento). Sin red.

Usa documentos inventados aquí, no los de la simulación: las reglas deben ser generales.
Uso: python pruebas/prueba_verificador.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from agente import seguimiento, verificar  # noqa: E402

ok, fallas = 0, []


def chequear(cond: bool, texto: str) -> None:
    global ok
    if cond:
        ok += 1
    else:
        fallas.append(texto)


DOC = """# Procedimiento de mantenimiento de equipos

| Campo | Valor |
|---|---|
| Código | DOC-01 |
| Estado | Vigente |

## 1. Propósito

Establecer cómo se mantienen los equipos de la sala de servidores.

## 2. Contratos

| Proveedor | Servicio | Fecha de renovación |
|---|---|---|
| Proveedor A | Mantenimiento preventivo de los equipos de aire acondicionado | 2026-05-01 |
| Proveedor B | Soporte de servidores | — |

## 3. Frecuencia

El mantenimiento preventivo se realiza cada seis meses y lo registra el jefe de soporte.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.1 | 2026-02-01 | Se agregan los responsables del mantenimiento (HAL-2025-009). |
"""
est = verificar.estructura({"DOC-01": DOC})
m = lambda c, accion=None: verificar.motivo_debil(c, "DOC-01", est, accion)  # noqa: E731
chequear("encabezado" in m("Proveedor | Servicio | Fecha de renovación"), "cabecera de tabla")
chequear("encabezado" in m("Procedimiento de mantenimiento de equipos"), "título del documento")
chequear("menos de 3" in m("Semestral"), "cita de una palabra")
chequear("propósito" in m("Establecer cómo se mantienen los equipos de la sala de servidores."), "propósito")
chequear("historial" in m("Se agregan los responsables del mantenimiento (HAL-2025-009)."), "historial de cambios")
chequear(m("El mantenimiento preventivo se realiza cada seis meses y lo registra el jefe de soporte.") == "", "contenido real")
chequear(m("Proveedor A · Mantenimiento preventivo de los equipos de aire acondicionado · 2026-05-01") == "", "fila de tabla")
chequear("acción comprometida" in m("Registrar cada mantenimiento con fecha y responsable en la bitácora",
                                       accion="Registrar cada mantenimiento con fecha y responsable en la bitácora."),
         "texto de la acción comprometida")
chequear(verificar.motivo_debil("Proveedor | Servicio | Fecha de renovación", "OTRO", est) == "", "documento sin estructura")

# Citas que unen elementos de una lista
lista = verificar.texto_para_citas("Se revisa:\n- Cuando cambia el proceso.\n- Después de un incidente.\n1. Al año.\n2. Tras una auditoría.")
for cita, caso in (("Cuando cambia el proceso. Después de un incidente. Al año.", "une elementos de una lista"),
                   ("1. Al año. 2. Tras una auditoría.", "conserva los números de la lista"),
                   (" | 1. Al año.", "empieza con « | »"),
                   ("Se revisa: (...) Después de un incidente.", "elisión «(...)»"),
                   ("D-01 §2 | Después de un incidente.", "repite la referencia dentro de las comillas")):
    chequear(verificar.clasificar_cita(cita, "D", {"D": lista}) == "literal", f"cita que {caso}")
chequear(verificar.clasificar_cita("Se revisa cada semana.", "D", {"D": lista}) == "no literal", "cita inventada")

# Filas con «|» dentro de las citas y sin columna de hallazgo
lote = [{"id": "A.9.9", "requisito": "r", "proceso": "p", "elementos": [{"codigo": "E1", "texto": "t", "recomendacion": False}]}]
resp = ('| A.9.9 | r | E1 Contradicho ← "ACT-1 | Equipo | — | sin evaluación" [DOC-01 §2] | N | DOC-01 no evalúa el equipo. |\n'
        "--- FIN SK-02 ---")
f = verificar.sk02(resp, "STOP", lote, {"DOC-01": "act-1 equipo — sin evaluación"}, "p", True, est, reconstruir=True)["resultados"][0]
chequear(f["resultado"] == "N" and f["evidencia"].startswith("DOC-01 no evalúa"), f"fila reconstruida: {f['resultado']}")

# Resultado v0.7.1
def fila(res, estados, nolit=(), debiles=None, id_r="Sí"):
    return {"resultado": res, "elementos": [{"codigo": f"E{i + 1}", "estado": s, "doc": "DOC-01"} for i, s in enumerate(estados)],
            "no_literales": list(nolit), "debiles": debiles or {}, "rec": set(), "id_r": id_r}

chequear(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"]))[0] == "Conforme", "conforme sin problemas")
chequear(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"], debiles={"E2": "x"}))[0] == "O", "cita débil → O")
chequear(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"], debiles={"E2": "el propósito del documento"}))[0]
         == "Conforme", "el propósito solo va a segunda pasada")
chequear(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"], nolit=["E2"]))[0] == "N", "cita no verificable → N")
chequear(verificar.resultado_v071(fila("O", ["Respalda", "Respalda"]))[0] == "O", "O del modelo se conserva")
chequear(verificar.resultado_v071(fila("O", ["Respalda", "Respalda"], nolit=["E1"]))[0] == "N",
         "O con un elemento sin cita verificable: ese elemento es «Falta» en el documento → N (criterios.md §4)")
chequear(verificar.resultado_v071(fila("N", ["Respalda", "Contradicho"]))[0] == "N", "N del modelo se conserva")
chequear(verificar.resultado_v071(fila("N", ["Falta", "Falta"], id_r="—"))[0] == "Sin evidencia",
         "ausencia total sin información documentada exigida")
chequear(verificar.resultado_v071(fila("N", ["Falta", "Falta"], id_r="Sí"))[0] == "N", "ausencia con información documentada exigida")
chequear(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"], debiles={"E1": "x"}), seguimiento=True)[0] == "O",
         "seguimiento con cita débil → O (no eficaz)")
chequear(seguimiento.etiqueta(verificar.resultado_v071(fila("Conforme", ["Respalda", "Respalda"]), seguimiento=True)[0]) == "EFICAZ",
         "seguimiento con contenido → eficaz")

# Coherencia del seguimiento (ISO 19011 6.7)
v = [{"codigo": "HAL-2025-009", "requisito": "8.1", "etiqueta": "EFICAZ", "origen": "SK-02 (Conforme)", "evidencia": "x",
      "clasificacion_reapertura": ""},
     {"codigo": "HAL-2025-010", "requisito": "A.7.4.9", "etiqueta": "EFICAZ", "origen": "SK-02 (Conforme)", "evidencia": "x",
      "clasificacion_reapertura": ""},
     {"codigo": "HAL-2025-011", "requisito": "7.3", "etiqueta": "EFICAZ", "origen": "SK-02 (Conforme)", "evidencia": "x",
      "clasificacion_reapertura": ""}]
seguimiento.coherencia(v, [{"id": "8.1", "resultado": "O", "evidencia": "y"}, {"id": "A.7.4.9", "resultado": "N", "evidencia": "y"},
                           {"id": "7.3", "resultado": "Conforme", "evidencia": "y"}])
chequear(v[0]["etiqueta"] == "NO EFICAZ" and v[0]["clasificacion_reapertura"] == "O", "mismo requisito con O → NO EFICAZ")
chequear(v[1]["etiqueta"] == "EFICAZ", "controles del Anexo A de otra edición: no se comparan")
chequear(v[2]["etiqueta"] == "EFICAZ", "requisito conforme: sigue eficaz")

print(f"OK {ok} · FALLAS {len(fallas)}")
for f in fallas:
    print(" -", f)
sys.exit(1 if fallas else 0)
