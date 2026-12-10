"""Prueba de humo de la interfaz (app.py) sin red y sin Gemini.

Usa streamlit.testing.v1.AppTest: recorre el acceso con contraseña y las pestañas, cambia de ejecución y de origen
de evidencias, y comprueba que no haya excepciones. No pulsa botones que llamen a Gemini, salvo «Ejecutar auditoría»
con la función auditar reemplazada por una simulada (así se prueba la estructura de la pantalla de ejecución).

Ejecutar:  .\\.venv\\Scripts\\python.exe -X utf8 pruebas\\prueba_app.py
"""

import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
os.chdir(RAIZ)
os.environ["GEMINI_API_KEY"] = "clave-falsa-de-prueba"  # habilita los botones; ninguno llama a Gemini aquí
os.environ["APP_PASSWORD"] = "prueba"

from streamlit.testing.v1 import AppTest  # noqa: E402

ok = fallas = 0


def comprobar(cond: bool, texto: str) -> None:
    global ok, fallas
    if cond:
        ok += 1
    else:
        fallas += 1
        print("FALLA:", texto)


def sin_excepciones(at: AppTest, paso: str) -> None:
    comprobar(not at.exception, f"{paso}: {[e.value for e in at.exception][:2]}")


at = AppTest.from_file(str(RAIZ / "app.py"), default_timeout=120).run()
sin_excepciones(at, "inicio")
comprobar(any("acceso" in t.value for t in at.title), "pide la contraseña")
at.text_input[0].input("incorrecta").run()
comprobar(any("incorrecta" in e.value for e in at.error), "rechaza una contraseña incorrecta")
at.text_input[0].input("prueba").run()
sin_excepciones(at, "acceso")
etiquetas = [t.label for t in at.tabs]
for p in ("📄 Evaluar política", "🔎 Auditoría", "💬 Chat", "🤝 Asistente", "ℹ️ Acerca de"):
    comprobar(p in etiquetas, f"pestaña {p}")
comprobar(not any("No hay clave" in w.value for w in at.warning), "lee la clave")

# la ejecución más reciente aparece primero (por la fecha del nombre, no por la fecha del archivo)
sel = next((s for s in at.selectbox if s.label == "Ejecución"), None)
comprobar(sel is not None, "selector de ejecuciones de la auditoría")
if sel is not None and sel.options:
    fechas = [o.split("_")[1] for o in sel.options if o.count("_") >= 2]
    comprobar(fechas == sorted(fechas, reverse=True), "ejecuciones ordenadas de la más reciente a la más antigua")
    for opcion in sel.options[:3]:
        sel.select(opcion).run()
        sin_excepciones(at, f"ver {opcion}")
        sel = next(s for s in at.selectbox if s.label == "Ejecución")

# pestaña Evaluar política (SK-01): el resultado guardado se ve en pantalla
for p in ("Resumen", "Matriz de controles", "Información al titular", "Recorrido y limitaciones", "Verificación"):
    comprobar(p in [t.label for t in at.tabs], f"SK-01: pestaña {p}")
comprobar(any(m.label == "Cumple parcialmente" for m in at.metric), "SK-01: conteo por estado")
from motor import vista  # noqa: E402
inf = next(RAIZ.glob("resultados/ejecucion_guardada_*/informe.md")).read_text(encoding="utf-8")
sec = vista.secciones(inf)
comprobar(len(vista.tabla(sec["matriz"])) >= 30 and vista.estados(sec["resumen"]).get("Cumple", 0) > 0,
          "SK-01: la matriz y los estados se leen del informe")
comprobar(sum(vista.estados(sec["resumen"]).values()) == 78, "SK-01: los estados suman los 78 controles")
est = next((m for m in at.multiselect if m.label == "Estado"), None)
if est is not None:
    est.set_value(["Cumple"]).run()
    sin_excepciones(at, "SK-01: filtrar la matriz")

# pestaña de formularios del PIMS (agente v0.8)
comprobar("📋 Formularios del PIMS" in [t.label for t in at.tabs], "pestaña Formularios del PIMS")
sel_f = next((s for s in at.selectbox if s.label == "Formulario"), None)
comprobar(sel_f is not None and len(sel_f.options) == 3, "tres formularios FOR-PIMS para elegir")
if sel_f is not None:
    for opcion in sel_f.options:
        sel_f.select(opcion).run()
        sin_excepciones(at, f"ver {opcion}")
        comprobar(any(opcion.split("_")[0] in m.value for m in at.markdown), f"vista previa de {opcion.split('_')[0]}")
        sel_f = next(s for s in at.selectbox if s.label == "Formulario")

radio = next((r for r in at.radio if "Subir documentos" in r.options), None)
if radio is not None:
    radio.set_value("Subir documentos").run()
    sin_excepciones(at, "subir documentos")
    radio = next(r for r in at.radio if "Subir documentos" in r.options)
    radio.set_value(radio.options[0]).run()

# «Ejecutar auditoría» con auditar simulada: st.status no puede quedar dentro de otro expander
at2 = AppTest.from_string(f"""
import sys
sys.path.insert(0, {str(RAIZ)!r})
import agente.auditar as m
from pathlib import Path
m.auditar = lambda *a, **k: {{"ok": False, "mensaje": "simulada", "carpeta": Path(".")}}
ruta = {str(RAIZ / 'app.py')!r}
exec(compile(Path(ruta).read_text(encoding="utf-8"), ruta, "exec"), {{"__file__": ruta, "__name__": "__main__"}})
""", default_timeout=120)
at2.session_state["autenticado"] = True
at2.run()
boton = next((b for b in at2.button if b.label == "Ejecutar auditoría"), None)
comprobar(boton is not None, "botón Ejecutar auditoría")
if boton is not None:
    boton.click().run()
    sin_excepciones(at2, "ejecutar auditoría (simulada)")

print(f"OK {ok} · FALLAS {fallas}")
sys.exit(1 if fallas else 0)
