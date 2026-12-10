"""Correo simulado del asistente del auditor (v0.6). No contiene lógica de la auditoría.

- Solo se aceptan destinatarios del dominio sintético (lista blanca); cualquier otro se bloquea aquí, aunque el resto
  del programa fallara.
- Cada correo se guarda como .eml (se abre con cualquier cliente de correo).
- Si ASISTENTE_SMTP está definida (p. ej., «localhost:1025», Mailpit en Docker), además se entrega a ese servidor
  local. Nunca se envía a Internet: Mailpit atrapa todo lo que recibe y lo muestra en http://localhost:8025.
"""

import os
import re
import smtplib
import socket
import uuid
from datetime import date, datetime, timedelta
from email.message import EmailMessage
from email.utils import formataddr, make_msgid
from pathlib import Path

DOMINIO_PERMITIDO = "unsa-simulada.example"
REMITENTE = f"auditoria.pims@{DOMINIO_PERMITIDO}"


class DestinatarioNoPermitido(ValueError):
    pass


def permitido(correo: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@" + re.escape(DOMINIO_PERMITIDO), correo or ""))


def smtp_configurado() -> tuple[str, int] | None:
    v = os.environ.get("ASISTENTE_SMTP", "").strip()
    if not v:
        return None
    host, _, puerto = v.partition(":")
    return host or "localhost", int(puerto or 1025)


def smtp_disponible() -> bool:
    s = smtp_configurado()
    if not s:
        return False
    try:
        with socket.create_connection(s, timeout=1):
            return True
    except OSError:
        return False


def ics(titulo: str, fecha: str, hora: str, lugar: str, descripcion: str, duracion_min: int = 60) -> str:
    """Invitación de calendario (RFC 5545), hora local de Lima sin zona (flotante)."""
    inicio = datetime.fromisoformat(f"{fecha}T{hora}")
    fin = inicio + timedelta(minutes=duracion_min)
    f = "%Y%m%dT%H%M%S"
    esc = lambda t: t.replace("\\", "\\\\").replace(";", r"\;").replace(",", r"\,").replace("\n", r"\n")  # noqa: E731
    return "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Agente de Auditoria PIMS-UNSA//Asistente//ES", "METHOD:REQUEST",
        "BEGIN:VEVENT", f"UID:{uuid.uuid4()}@{DOMINIO_PERMITIDO}", f"DTSTAMP:{datetime.now().strftime(f)}",
        f"DTSTART:{inicio.strftime(f)}", f"DTEND:{fin.strftime(f)}", f"SUMMARY:{esc(titulo)}",
        f"LOCATION:{esc(lugar)}", f"DESCRIPTION:{esc(descripcion)}", "END:VEVENT", "END:VCALENDAR", ""])


def construir(para: str, nombre_para: str, asunto: str, cuerpo: str, firmante: str,
              adjunto_ics: str | None = None, adjuntos: list[tuple[str, bytes]] | None = None) -> EmailMessage:
    """`adjuntos`: [(nombre de archivo, contenido)]; .csv y .md van como texto."""
    if not permitido(para):
        raise DestinatarioNoPermitido(f"Destinatario fuera del dominio permitido ({DOMINIO_PERMITIDO}): {para}")
    m = EmailMessage()
    m["From"] = formataddr((f"{firmante} (equipo auditor)", REMITENTE))
    m["To"] = formataddr((nombre_para, para))
    m["Reply-To"] = REMITENTE
    m["Subject"] = asunto
    m["Date"] = datetime.now().astimezone().strftime("%a, %d %b %Y %H:%M:%S %z")
    m["Message-ID"] = make_msgid(domain=DOMINIO_PERMITIDO)
    m["X-Simulacion"] = "DOCUMENTO SINTETICO - SIMULACION ACADEMICA"
    m.set_content(cuerpo)
    if adjunto_ics:
        m.add_attachment(adjunto_ics.encode("utf-8"), maintype="text", subtype="calendar",
                         filename="citacion.ics", params={"method": "REQUEST"})
    for nombre, datos in adjuntos or []:
        sub = {"csv": "csv", "md": "markdown"}.get(nombre.rsplit(".", 1)[-1], "plain")
        m.add_attachment(datos, maintype="text", subtype=sub, filename=nombre)
    return m


def guardar_eml(m: EmailMessage, carpeta: Path, nombre: str) -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / f"{nombre}.eml"
    ruta.write_bytes(bytes(m))
    return ruta


def enviar_smtp(mensajes: list[EmailMessage]) -> int:
    """Entrega al servidor SMTP local (Mailpit). Vuelve a comprobar la lista blanca antes de enviar."""
    s = smtp_configurado()
    if not s:
        return 0
    for m in mensajes:
        for d in m.get_all("To", []):
            correo = d.split("<")[-1].rstrip(">").strip()
            if not permitido(correo):
                raise DestinatarioNoPermitido(correo)
    with smtplib.SMTP(*s, timeout=10) as srv:
        for m in mensajes:
            srv.send_message(m)
    return len(mensajes)


def api_mailpit() -> str | None:
    """URL de la API de Mailpit: ASISTENTE_MAILPIT_API o, si hay ASISTENTE_SMTP, el mismo host en el puerto 8025."""
    if os.environ.get("ASISTENTE_MAILPIT_API"):
        return os.environ["ASISTENTE_MAILPIT_API"].rstrip("/")
    s = smtp_configurado()
    return f"http://{s[0]}:8025" if s else None


def leer_mailpit(para: str = REMITENTE, limite: int = 200) -> list[dict]:
    """Mensajes recibidos por `para` en Mailpit (las respuestas de los implicados al equipo auditor).
    Solo lee del servidor local; nunca de un buzón real."""
    import json
    import urllib.request
    base = api_mailpit()
    if not base:
        raise RuntimeError("Mailpit no está configurado (ASISTENTE_SMTP).")
    lista = json.load(urllib.request.urlopen(f"{base}/api/v1/messages?limit={limite}", timeout=10))
    out = []
    for m in lista.get("messages", []):
        if not any(d.get("Address", "").lower() == para.lower() for d in m.get("To") or []):
            continue
        det = json.load(urllib.request.urlopen(f"{base}/api/v1/message/{m['ID']}", timeout=10))
        out.append({"id": m["MessageID"] or m["ID"], "de": (m.get("From") or {}).get("Address", ""),
                    "asunto": m.get("Subject", ""), "fecha": m.get("Created", ""), "texto": det.get("Text", "")})
    return out


def fecha_legible(fecha: str) -> str:
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
             "noviembre", "diciembre"]
    d = date.fromisoformat(fecha)
    return f"{dias[d.weekday()]} {d.day} de {meses[d.month - 1]} de {d.year}"
