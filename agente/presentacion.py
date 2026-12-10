"""Componentes de presentación de la interfaz (interfaz v0.9).

Adaptado de la propuesta alternativa del equipo (Fase 6.1): menú lateral, tarjetas de indicadores, insignias,
actividad reciente, etapas y citas. Todo texto que viene de los resultados se escapa antes de insertarlo en HTML.
"""

from datetime import datetime
from html import escape
from pathlib import Path

import streamlit as st

# Secciones del menú; el orden debe coincidir con los iconos de interfaz.css
PAGINAS = ("Inicio", "Ejecutar auditoría", "Resultados", "Revisión del equipo", "Informes y formularios",
           "Evaluar política", "Chat", "Asistente", "Acerca de")

# Estado → (texto visible, tono). Un estado desconocido conserva su texto con tono neutral.
ESTADOS = {
    "Conforme": ("Conforme", "verde"), "N": ("No conformidad", "rojo"), "O": ("Observación", "ambar"),
    "M": ("Oportunidad de mejora", "azul"), "Sin evidencia": ("Sin evidencia", "neutral"),
    "Pendiente": ("Pendiente", "neutral"), "Confirmado": ("Confirmado", "verde"),
    "Reclasificado a N": ("Reclasificado a N", "azul"), "Reclasificado a O": ("Reclasificado a O", "azul"),
    "Reclasificado a M": ("Reclasificado a M", "azul"), "Descartado": ("Descartado", "rojo"),
    "literal": ("Cita literal comprobada", "verde"), "en otro documento": ("Literal, en otro documento", "ambar"),
    "aproximada": ("Cita aproximada", "ambar"), "no encontrada": ("No encontrada", "rojo"),
    "falta declarada": ("Falta declarada", "neutral"), "prueba sobre registros": ("Prueba sobre registros", "azul"),
    "documento inexistente": ("Documento inexistente", "rojo"), "no comprobable": ("No comprobable", "neutral"),
    "EFICAZ": ("Eficaz", "verde"), "NO EFICAZ": ("No eficaz", "rojo"), "EN PLAZO": ("En plazo", "azul"),
}


def estilos() -> None:
    css = Path(__file__).with_name("interfaz.css").read_text(encoding="utf-8")
    st.html("<style>" + css + "</style>")


def ir(pagina: str) -> None:
    """Para usar en on_click: cambia de sección antes de volver a dibujar el menú."""
    st.session_state["pagina"] = pagina


def menu() -> str:
    # enlace directo a una sección: ?seccion=Resultados (solo al abrir la sesión)
    if "pagina" not in st.session_state and st.query_params.get("seccion") in PAGINAS:
        st.session_state["pagina"] = st.query_params["seccion"]
    with st.sidebar:
        st.html('<div class="pims-marca"><i aria-hidden="true">PIMS</i><div><b>Auditoría PIMS</b>'
                '<small>UNSA · ISO/IEC 27701:2025</small></div></div>')
        with st.container(key="pims_nav"):
            return st.radio("Navegación", PAGINAS, key="pagina", label_visibility="collapsed")


def cabecera(titulo: str, descripcion: str) -> None:
    st.title(titulo)
    st.caption(descripcion)


def insignia(estado: str) -> str:
    texto, tono = ESTADOS.get(estado, (estado, "neutral"))
    return f'<span class="pims-pill {tono}">{escape(str(texto))}</span>'


def insignias(estados: list[str]) -> None:
    st.html("<div>" + "".join(insignia(e) for e in estados) + "</div>")


def insignias_con_codigo(pares: list[tuple[str, str]]) -> None:
    """Insignia de estado seguida de un código o cantidad, sin partir el par entre líneas."""
    st.html('<div class="pims-pares">' + "".join(f'<span>{insignia(e)}<small>{escape(t)}</small></span>' for e, t in pares)
            + "</div>")


def indicadores(datos: list[tuple], columnas: int = 4) -> None:
    """datos: (título, valor, nota, tono)."""
    tarjetas = [f'<article class="pims-kpi {tono}"><span>{escape(titulo)}</span><strong>{escape(str(valor))}</strong>'
                f'<small>{escape(nota)}</small></article>' for titulo, valor, nota, tono in datos]
    st.html(f'<div class="pims-metricas" style="--cols:{int(columnas)}">' + "".join(tarjetas) + "</div>")


def fecha_corta(fecha: str) -> str:
    if not fecha:
        return "Sin fecha"
    try:
        return datetime.fromisoformat(fecha).strftime("%d/%m/%Y · %H:%M")
    except ValueError:
        return fecha


def actividad(filas: list[dict]) -> None:
    """filas: titulo, detalle, fecha (ISO)."""
    elementos = [f'<li><div><strong>{escape(f["titulo"])}</strong><small>{escape(f["detalle"])}</small></div>'
                 f'<time>{escape(fecha_corta(f["fecha"]))}</time></li>' for f in filas]
    if elementos:
        st.html('<ul class="pims-actividad">' + "".join(elementos) + "</ul>")
    else:
        st.caption("Todavía no hay actividad registrada.")


def etapas(lista: list[dict]) -> None:
    """lista: etapa, actividad, estado, tono."""
    tarjetas = [f'<li class="{e["tono"]}"><span>{escape(e["etapa"])}</span><strong>{escape(e["actividad"])}</strong>'
                f'<small>{escape(e["estado"])}</small></li>' for e in lista]
    st.html('<ol class="pims-etapas" aria-label="Etapas de la ejecución">' + "".join(tarjetas) + "</ol>")


def cita(texto: str, atribucion: str) -> None:
    st.html(f'<figure class="pims-cita"><figcaption>{escape(atribucion)}</figcaption>'
            f'<blockquote>{escape(texto)}</blockquote></figure>')
