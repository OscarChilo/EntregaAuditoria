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

# chat: dónde está realmente una cita atribuida a otro documento
from agente import verificar as _v  # noqa: E402
_docs = {"SIM-PIMS-05": _v.norm("Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20."), "SIM-PIMS-06": _v.norm("Otro texto.")}
chequear(_v.clasificar_cita("el plan se presentó al CPSI", "SIM-PIMS-06", _docs) == "literal en otro documento"
         and _v.documentos_con_cita("el plan se presentó al CPSI", _docs) == ["SIM-PIMS-05"], "cita en otro documento: se indica cuál")

# evidencias: un PDF de varias páginas lleva una marca por página; un .md, ninguna
import tempfile as _tf  # noqa: E402
from pathlib import Path as _P  # noqa: E402
from agente import evidencias as _ev  # noqa: E402
from motor import documento as _doc  # noqa: E402
_orig = _doc.extraer_paginas
with _tf.TemporaryDirectory() as _d:
    (_P(_d) / "pol.pdf").write_bytes(b"x")
    (_P(_d) / "doc.md").write_text("# Documento\ntexto", encoding="utf-8")
    _doc.extraer_paginas = lambda r: ["uno", "dos"] if r.endswith(".pdf") else _orig(r)
    try:
        _l = {d["archivo"]: d["texto"] for d in _ev.cargar(_P(_d))}
    finally:
        _doc.extraer_paginas = _orig
chequear(_l["pol.pdf"] == "[página 1]\nuno\n[página 2]\ndos" and "[página" not in _l["doc.md"], "marcas de página solo en PDF")

# ubicar: documento, versión, sección y fragmento de una cita (sin IA), con los documentos de la simulación
from agente import ubicar as _u  # noqa: E402
_sim = _ev.cargar(_P(__file__).resolve().parents[1] / "simulacion" / "documentos")
_x = _u.ubicar("el plan se presentó al CPSI el 2026-07-20", "SIM-PIMS-06", _sim)
chequear(_x["estado"] == "en otro documento" and _u.etiqueta(_x) == "SIM-PIMS-05 v3.1 · § 6. Riesgo residual"
         and "Nota de la OPDP" in _x["fragmento"], "ubicar: cita en otro documento, con versión y sección")
_x = _u.ubicar("Principio: 2. Proporcionalidad: se recogen solo los datos necesarios.", "SIM-PIMS-02", _sim)
chequear(_x["estado"] == "aproximada" and _x["seccion"] == "3. Principios", "ubicar: cita aproximada en su sección")
chequear(_u.ubicar("texto que no existe en ningún documento", "SIM-PIMS-02", _sim)["estado"] == "no encontrada",
         "ubicar: cita inexistente")
_x = _u.ubicar("x" * 10, "RG-03", _sim, {"RG-03": {"Tabla de la BD": "core_asset", "Prueba": "P", "Población": "5"}})
chequear(_x["estado"] == "prueba sobre registros" and "core_asset" in _u.etiqueta(_x), "ubicar: evidencia de la BD")
chequear([c["codigo"] for c in _u.citas('"uno dos tres cuatro" [SIM-PIMS-01 §2] · Falta [SIM-PIMS-03 §2]')]
         == ["SIM-PIMS-01", "SIM-PIMS-03"], "ubicar: citas y faltas declaradas")

print(f"OK {ok} · FALLAS {len(fallas)}")
for f in fallas:
    print(" -", f)
sys.exit(1 if fallas else 0)
