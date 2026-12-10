"""Chat sobre una ejecución guardada (del agente de auditoría o de SK-01). Una llamada a Gemini por pregunta.

El contexto es completo (resultados + documentos de esa ejecución), no RAG: los tamaños actuales
caben en una llamada (≈ 20–30 mil tokens).
"""

import csv
import re
from pathlib import Path

from agente import evidencias, verificar

RAIZ = Path(__file__).resolve().parent.parent
ARCH_INSTRUCCIONES = Path(__file__).resolve().parent / "chat_instrucciones.md"


def _csv_compacto(ruta: Path, columnas: list[str]) -> str:
    with ruta.open(encoding="utf-8-sig") as f:
        filas = list(csv.DictReader(f))
    l = ["| " + " | ".join(columnas) + " |", "|" + "---|" * len(columnas)]
    l += ["| " + " | ".join((r.get(c) or "").replace("|", "/") for c in columnas) + " |" for r in filas]
    return "\n".join(l)


def _leer(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def resumen_conteos(carpeta: Path) -> str:
    """Conteos calculados sin IA: el modelo los usa tal cual en vez de contarlos (evita cifras equivocadas)."""
    from collections import Counter
    lista = Counter(f.get("Resultado propuesto", "") for f in _leer(carpeta / "lista_verificacion.csv"))
    hall = Counter(f.get("Clasificación", "") for f in _leer(carpeta / "hallazgos.csv"))
    seg = Counter(f.get("Resultado", "") for f in _leer(carpeta / "seguimiento.csv"))
    rev = Counter(f.get("Revisión del equipo", "") for f in _leer(carpeta / "revision_equipo.csv"))
    l = ["<<<RESUMEN DE LA EJECUCIÓN (conteos calculados sin IA; úsalos tal cual)>>>",
         f"- Requisitos evaluados: {sum(lista.values())} — " + ", ".join(f"{k}: {v}" for k, v in sorted(lista.items())),
         f"- Hallazgos propuestos: {sum(hall.values())} — N: {hall.get('N', 0)}, O: {hall.get('O', 0)}, M: {hall.get('M', 0)}"]
    if seg:
        l.append("- Seguimiento de hallazgos anteriores: " + ", ".join(f"{k} {v}" for k, v in sorted(seg.items())))
    l.append("- Revisión del equipo: " + (", ".join(f"{k}: {v}" for k, v in sorted(rev.items()) if k)
                                         if rev else "sin decisiones registradas (todo está pendiente)"))
    return "\n".join(l)


def contexto(carpeta: Path, carpeta_evidencias: Path | None = None) -> tuple[str, dict[str, str]]:
    """Texto de contexto y {código: texto normalizado} de los documentos, para verificar citas."""
    partes, docs = [], {}
    if (carpeta / "lista_verificacion.csv").exists():  # ejecución del agente
        partes.append(resumen_conteos(carpeta))
        partes.append("<<<RESULTADOS DE LA AUDITORÍA (propuestos por el agente)>>>\n"
                      + _csv_compacto(carpeta / "lista_verificacion.csv",
                                      ["Código de requisito", "Requisito", "Resultado propuesto", "Alerta del verificador",
                                       "Evidencia encontrada", "Elementos (detalle)"]))
        for nombre in ("hallazgos.csv", "plan_accion.csv", "seguimiento.csv", "revision_equipo.csv"):
            if (carpeta / nombre).exists():
                with (carpeta / nombre).open(encoding="utf-8-sig") as f:
                    cab = next(csv.reader(f), [])
                partes.append(f"<<<{nombre}>>>\n" + _csv_compacto(carpeta / nombre, cab))
        if carpeta_evidencias and carpeta_evidencias.exists():
            lista = evidencias.cargar(carpeta_evidencias)
            partes.append(evidencias.bloque(lista))
            docs = {d["codigo"]: verificar.norm(d["texto"]) for d in lista}
    else:  # ejecución de SK-01
        partes.append("<<<INFORME DE SK-01 (respuesta del modelo con aviso de verificación)>>>\n"
                      + (carpeta / "informe.md").read_text(encoding="utf-8"))
        enviado = (carpeta / "documento_enviado.txt").read_text(encoding="utf-8")
        partes.append(enviado)
        docs = {"DOCUMENTO": verificar.norm(enviado)}
    return "\n\n".join(partes), docs


def responder(pregunta: str, carpeta: Path, historial: list[dict], modelo: str,
              carpeta_evidencias: Path | None = None) -> dict:
    from conexion.gemini import generar
    ctx, docs = contexto(carpeta, carpeta_evidencias)
    previas = "\n".join(f"{m['rol']}: {m['texto']}" for m in historial[-6:])
    partes = [ctx, f"Conversación previa (resumen):\n{previas or '—'}", f"Pregunta del usuario: {pregunta}"]
    r = generar(ARCH_INSTRUCCIONES.read_text(encoding="utf-8"), partes, modelo)
    if "error" in r:
        from conexion.gemini import mensaje_error
        return {"texto": mensaje_error(r["error"]), "avisos": [], "uso": None, "error": r["error"]}
    avisos = []
    for m in re.finditer(r"[\"“«]([^\"”»]{12,}?)[\"”»]\s*\[([A-Za-z0-9._-]+)?", r["texto"]):
        cat = verificar.clasificar_cita(m.group(1), m.group(2), docs) if docs else "sin documentos para comparar"
        if cat == "literal en otro documento":
            donde = ", ".join(verificar.documentos_con_cita(m.group(1), docs))
            avisos.append(f"La cita es literal, pero está en {donde}, no en {m.group(2)}: «{m.group(1)[:90]}»")
        elif cat != "literal":
            avisos.append(f"Cita {cat}: «{m.group(1)[:90]}»")
    return {"texto": r["texto"], "avisos": avisos, "uso": r.get("uso")}
