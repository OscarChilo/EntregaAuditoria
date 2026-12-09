"""Registros del Anexo A de ISO/IEC 27701:2025 (bloque 3 de formularios, 2026-12-09) — fuente única.

La usan:
  * bd_pims_unsa/generar_BD-PIMS-UNSA_registros_anexo_A.py  → BD-PIMS-UNSA_registros_anexo_A_PostgreSQL.sql
    (core_asset, core_personaldataimpactassessment, core_personaldataoperation, core_consent(+history),
     core_arcorequest(+history))
  * simulacion/generar_documentos_SIM-PIMS_2019-2026.py      → SIM-PIMS-21 a SIM-PIMS-28

Coherencia con la historia (simulacion_2019_2026_datos.py y los documentos SIM-PIMS v3.1):
  * Un activo de datos por actividad del RAT (SIM-PIMS-09) + correo institucional en la nube (HAL-2024-002)
    + telepsicología (nueva en 2026-04, fuera del RAT v3.1).
  * S-08: RAT-06 sin plazo de conservación (también en el activo, el aviso y la tabla de conservación).
  * S-09: el acceso solo «informa»; no se entrega copia (también en el registro ARCO).
  * A-02: la base de la transferencia internacional de las aulas virtuales está pendiente de documentar.
  * HAL-2025-001: el proveedor nuevo de aulas virtuales (2025-04) no tiene contrato de encargo firmado.
  * Vacíos nuevos: S-15 (consentimientos de Bienestar 2026 sin evidencia) y S-16 (EIPD de telepsicología vacía).
Datos de titulares: códigos y nombres de relleno («Titular simulado 0001»); ningún dato real.
"""
import hashlib
import random
from datetime import date, timedelta

# Ids de core_process (orden de BD-PIMS-UNSA_semilla_procesos.csv)
PROC = {"PR-E01": 1, "PR-E02": 2, "PR-O01": 3, "PR-O02": 4, "PR-O03": 5, "PR-O04": 6, "PR-O05": 7, "PR-O06": 8,
        "PR-S01": 9, "PR-S02": 10, "PR-O07": 11}
CORTE = "2026-10-15"  # corte de los registros que lee AUD-2026-001

# ------------------------------------------------------------------------------------------------ activos de datos
# rat, código, nombre, proceso, dueño, custodio, ubicación, categoría (catálogo ASSET_CATEGORY), clasificación
# (1 Pública · 2 Interna · 3 Confidencial · 4 Restringida), frecuencia (1 Diaria · 2 Semanal · 3 Mensual · 4 Ocasional),
# C, I, D, finalidad, categorías de datos, rol, base, origen, conservación, eliminación, transferencias nacionales,
# flujos internacionales, desde
ACTIVOS = [
    dict(rat="RAT-01", code="ACT-INF-001", name="Base de datos de postulantes", proc="PR-O01", owner="Directora de Admisión",
         cust="Jefe de la OTI", loc="Centro de datos de la OTI", cat="3", clas="3", freq="3", cid=(4, 4, 3),
         purpose="Seleccionar a los ingresantes", cats=["identificación", "contacto", "colegio de procedencia", "notas del examen"],
         role="Responsable", basis="Ejercicio de funciones públicas (Ley Universitaria)", origin="Formulario de inscripción del postulante",
         retention="5 años después del proceso", disposal="Borrado seguro de la base y destrucción certificada de expedientes",
         nat=[], intl=[], desde="2019-03-01"),
    dict(rat="RAT-02", code="ACT-INF-002", name="Sistema académico (matrícula y registro)", proc="PR-O02", owner="Director de Servicios Académicos",
         cust="Jefe de la OTI", loc="Centro de datos de la OTI", cat="2", clas="3", freq="1", cid=(4, 5, 4),
         purpose="Gestionar la vida académica y emitir grados", cats=["identificación", "contacto", "historial académico"],
         role="Responsable", basis="Ejercicio de funciones públicas", origin="Matrícula del estudiante",
         retention="Permanente (historial académico, por obligación legal)", disposal="No se elimina (conservación permanente)",
         nat=["Superintendencia de educación universitaria (registro de grados)"], intl=[], desde="2019-03-01"),
    dict(rat="RAT-03", code="ACT-INF-003", name="Historias clínicas y fichas socioeconómicas", proc="PR-O03", owner="Jefa de la Unidad de Salud y Psicopedagogía",
         cust="Jefa de la Unidad de Salud y Psicopedagogía", loc="Archivo con llave del tópico y sistema de bienestar", cat="3", clas="4", freq="1", cid=(5, 4, 3),
         purpose="Otorgar becas, comedor y atención médica", cats=["salud (sensible)", "socioeconómicos (sensible)", "identificación"],
         role="Responsable", basis="Consentimiento expreso por escrito", origin="Ficha del estudiante y consulta médica",
         retention="3 años después del egreso", disposal="Destrucción certificada (papel) y borrado seguro", nat=[], intl=[], desde="2019-03-01"),
    dict(rat="RAT-04", code="ACT-INF-004", name="Legajos y planillas del personal", proc="PR-S01", owner="Jefe de la Unidad de Recursos Humanos",
         cust="Jefe de la Unidad de Recursos Humanos", loc="Archivo de personal y sistema de planillas", cat="3", clas="3", freq="3", cid=(4, 5, 4),
         purpose="Gestionar la relación laboral y las planillas", cats=["identificación", "laborales", "bancarios", "salud ocupacional"],
         role="Responsable", basis="Relación laboral", origin="Legajo del trabajador",
         retention="30 años (obligación previsional)", disposal="Destrucción certificada al vencer el plazo",
         nat=["Entidades previsionales", "Administración tributaria"], intl=[], desde="2019-03-01"),
    dict(rat="RAT-05", code="ACT-SRV-001", name="Plataforma de aulas virtuales en la nube", proc="PR-O02", owner="Director de Servicios Académicos",
         cust="Jefe de la OTI", loc="Nube del proveedor (servidores en el extranjero)", cat="4", clas="2", freq="1", cid=(3, 3, 5),
         purpose="Dictar clases virtuales", cats=["identificación", "correo institucional", "actividad en cursos"],
         role="Responsable", basis="Ejercicio de funciones públicas", origin="Alta automática desde el sistema académico",
         retention="Hasta 1 año después del cierre del semestre", disposal="Borrado por el proveedor con constancia",
         nat=[], intl=[{"pais": "Estados Unidos (simulado)", "destinatario": "Proveedor de la plataforma (encargado)", "base": "Pendiente de documentar"}],
         desde="2020-04-13"),
    dict(rat="RAT-06", code="ACT-INF-005", name="Base de egresados y bolsa de trabajo", proc="PR-O04", owner="Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado",
         cust="Jefe de la OTI", loc="Portal de la bolsa de trabajo", cat="3", clas="3", freq="2", cid=(3, 3, 2),
         purpose="Difundir ofertas laborales y conectar con empleadores", cats=["identificación", "contacto", "CV"],
         role="Responsable", basis="Consentimiento del egresado", origin="Registro del egresado en el portal",
         retention=None, disposal=None,  # S-08
         nat=["Empresas empleadoras (CV con consentimiento)"], intl=[], desde="2019-03-01"),
    dict(rat="RAT-07", code="ACT-INF-006", name="Notas de exámenes por convenio (Centro de Idiomas)", proc="PR-O07", owner="Director del Centro de Idiomas",
         cust="Director del Centro de Idiomas", loc="Sistema del Centro de Idiomas", cat="3", clas="3", freq="4", cid=(3, 4, 2),
         purpose="Calificar exámenes según las instrucciones de la institución", cats=["identificación", "notas"],
         role="Encargado", basis="Contrato con la institución (responsable)", origin="Lista enviada por la institución en convenio",
         retention="Según instrucciones del responsable (máximo 1 año)", disposal="Devolución a la institución y borrado",
         nat=["Institución en convenio (devolución de resultados)"], intl=[], desde="2019-03-01"),
    dict(rat="RAT-08", code="ACT-INF-007", name="Registro de proyectos y participantes de investigación", proc="PR-O05", owner="Director de Investigación",
         cust="Director de Investigación", loc="Sistema de gestión de la investigación", cat="3", clas="3", freq="3", cid=(4, 3, 2),
         purpose="Registrar proyectos y participantes", cats=["identificación", "contacto", "datos del proyecto"],
         role="Responsable", basis="Consentimiento de los participantes", origin="Formulario de consentimiento del participante",
         retention="10 años después del cierre del proyecto", disposal="Anonimización y borrado de identificadores",
         nat=["Entidades financiadoras (solo informes agregados)"], intl=[], desde="2022-08-15"),
    dict(rat="—", code="ACT-SRV-002", name="Correo institucional en la nube", proc="PR-S02", owner="Jefe de la OTI",
         cust="Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones", loc="Nube del proveedor de correo", cat="4", clas="2", freq="1", cid=(4, 3, 5),
         purpose="Comunicación institucional", cats=["identificación", "correo institucional", "contenido de mensajes"],
         role="Responsable", basis="Ejercicio de funciones públicas", origin="Alta del usuario institucional",
         retention="Mientras dure el vínculo con la universidad + 1 año", disposal="Baja de la cuenta y borrado por el proveedor",
         nat=[], intl=[{"pais": "Estados Unidos (simulado)", "destinatario": "Proveedor de correo (encargado)", "base": "Cláusulas contractuales del proveedor (contrato 2025-01)"}],
         desde="2024-03-04"),
    dict(rat="— (no figura en el RAT v3.1)", code="ACT-SRV-003", name="Telepsicología (videoconsultas y fichas en línea)", proc="PR-O03", owner="Jefa de la Unidad de Salud y Psicopedagogía",
         cust="Jefe de la OTI", loc="Plataforma de videoconsulta en la nube", cat="4", clas="4", freq="1", cid=(5, 4, 4),
         purpose="Atención psicológica a distancia", cats=["salud mental (sensible)", "identificación", "contacto"],
         role="Responsable", basis="Consentimiento expreso", origin="Solicitud de cita del estudiante",
         retention="3 años después del egreso", disposal="Borrado seguro", nat=[], intl=[], desde="2026-04-06"),
]

# ------------------------------------------------------------------------------------------------ EIPD (una por activo)
# El Sistema PIMS-UNSA crea la EIPD sola al marcar el activo como de datos personales; los campos de análisis nacen
# vacíos. Clave: código del activo.
EIPD = {
    "ACT-INF-003": dict(fecha="2025-06-16", resp="Jefa de la OPDP", nec="Necesaria para otorgar becas y atención de salud; no hay alternativa sin datos de salud.",
                        prop="Solo los datos de salud y socioeconómicos indispensables; acceso limitado al personal de salud.",
                        riesgos="Exposición de datos sensibles; discriminación; acceso indebido al archivo físico.",
                        medidas="Archivo con llave; acceso restringido; consentimiento expreso por escrito; registro de accesos.",
                        aceptable=True, consulta=False, concl="Riesgo residual medio, aceptado por el CPSI (primera evaluación 2020-09-15, HAL-2019-E02; actualizada en 2022 y 2025).",
                        prox="2027-06-16"),
    "ACT-SRV-001": dict(fecha="2025-04-14", resp="Jefa de la OPDP", nec="Necesaria para el dictado virtual.", prop="Datos mínimos de identificación y actividad.",
                        riesgos="Transferencia internacional; acceso del proveedor; conservación más allá del semestre.",
                        medidas="Contrato de encargo (en trámite con el proveedor nuevo); borrado semestral; cifrado en tránsito.",
                        aceptable=False, consulta=False, concl="Riesgo residual no aceptable hasta firmar el contrato de encargo con el proveedor nuevo (HAL-2025-001).",
                        prox="2026-12-15"),
    "ACT-SRV-002": dict(fecha="2025-02-28", resp="Jefe de la OTI", nec="Necesaria para la comunicación institucional.", prop="Cuentas institucionales; sin datos sensibles por política.",
                        riesgos="Acceso indebido a buzones; transferencia internacional.", medidas="Doble factor; cláusulas contractuales; registro de accesos.",
                        aceptable=True, consulta=False, concl="Riesgo residual bajo (anexo 2 de SIM-PIMS-04, HAL-2024-002).", prox="2027-02-28"),
    "ACT-SRV-003": None,  # S-16: creada sola el 2026-04-06; nadie la completó
}
NO_REQUIERE = ("No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas "
               "(evaluación de necesidad del 2025-06-16).")

# ------------------------------------------------------------------------------------------------ transferencias y divulgaciones
# (fecha, tipo, activo, destinatario, finalidad, base, responsable, transfronteriza, país, categorías, descripción, anula)
OPERACIONES = [
    ("2023-07-14", "Transferencia nacional", "ACT-INF-002", "Superintendencia de educación universitaria", "Registro de grados 2023-I", "Obligación legal", "Director de Servicios Académicos", False, "", ["identificación", "grado"], "Padrón de graduados 2023-I", None),
    ("2024-07-12", "Transferencia nacional", "ACT-INF-002", "Superintendencia de educación universitaria", "Registro de grados 2024-I", "Obligación legal", "Director de Servicios Académicos", False, "", ["identificación", "grado"], "Padrón de graduados 2024-I", None),
    ("2024-10-03", "Divulgación jurídicamente vinculante", "ACT-INF-004", "Fiscalía (requerimiento simulado)", "Investigación fiscal", "Mandato legal (requerimiento escrito)", "Jefe de la Unidad de Recursos Humanos", False, "", ["identificación", "laborales"], "Copia del legajo de un trabajador; revisada por Asesoría Jurídica", None),
    ("2025-01-31", "Transferencia nacional", "ACT-INF-004", "Entidades previsionales y administración tributaria", "Declaraciones anuales", "Obligación legal", "Jefe de la Unidad de Recursos Humanos", False, "", ["identificación", "remuneraciones"], "Declaración anual 2024", None),
    ("2025-02-03", "Flujo transfronterizo", "ACT-SRV-001", "Proveedor nuevo de aulas virtuales (encargado)", "Dictado de clases virtuales", "Pendiente de documentar", "Jefe de la OTI", True, "Estados Unidos (simulado)", ["identificación", "correo institucional", "actividad en cursos"], "Inicio del servicio con el proveedor nuevo", None),
    ("2025-07-11", "Transferencia nacional", "ACT-INF-002", "Superintendencia de educación universitaria", "Registro de grados 2025-I", "Obligación legal", "Director de Servicios Académicos", False, "", ["identificación", "grado"], "Padrón de graduados 2025-I", None),
    ("2026-01-30", "Transferencia nacional", "ACT-INF-004", "Entidades previsionales y administración tributaria", "Declaraciones anuales", "Obligación legal", "Jefe de la Unidad de Recursos Humanos", False, "", ["identificación", "remuneraciones"], "Declaración anual 2025", None),
    ("2026-05-20", "Divulgación a terceros", "ACT-INF-005", "Empresa empleadora simulada A", "Postulación a una oferta laboral", "Consentimiento del egresado", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", False, "", ["identificación", "contacto", "CV"], "CV de 12 egresados que postularon", None),
    ("2026-05-22", "Divulgación a terceros", "ACT-INF-005", "Empresa empleadora simulada B", "Postulación a una oferta laboral", "Consentimiento del egresado", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", False, "", ["identificación", "contacto", "CV"], "Registro duplicado por error", None),
    ("2026-05-23", "Anulación", "ACT-INF-005", "Empresa empleadora simulada B", "Anula el registro del 2026-05-22", "—", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", False, "", ["CV"], "El envío no se realizó", 9),
    ("2026-06-30", "Devolución al responsable", "ACT-INF-006", "Institución en convenio simulada 1", "Entrega de resultados de exámenes", "Contrato con la institución", "Director del Centro de Idiomas", False, "", ["identificación", "notas"], "Resultados del examen de junio y borrado posterior", None),
    ("2026-07-10", "Transferencia nacional", "ACT-INF-002", "Superintendencia de educación universitaria", "Registro de grados 2026-I", "Obligación legal", "Director de Servicios Académicos", False, "", ["identificación", "grado"], "Padrón de graduados 2026-I", None),
]

# ------------------------------------------------------------------------------------------------ encargados, corresponsables y convenios
ENCARGADOS = [  # (código, encargado, servicio, activo, desde, hasta, contrato, estado del contrato, ubicación de los datos)
    ("ENC-01", "Proveedor A de aulas virtuales (simulado)", "Plataforma de aulas virtuales", "ACT-SRV-001", "2020-04-13", "2025-02-28",
     "Adenda de encargo del 2021-03-30 (HAL-2020-002), extendida a las 14 facultades el 2023-06-20", "Terminado; datos borrados con constancia del 2025-05-02", "Extranjero"),
    ("ENC-02", "Proveedor B de aulas virtuales (simulado)", "Plataforma de aulas virtuales", "ACT-SRV-001", "2025-02-03", None,
     "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %)", "**Sin contrato de encargo firmado**", "Extranjero"),
    ("ENC-03", "Proveedor de correo institucional (simulado)", "Correo en la nube", "ACT-SRV-002", "2024-03-04", None,
     "Contrato con cláusulas de encargo (2025-01)", "Vigente", "Extranjero"),
    ("ENC-04", "Empresa de digitalización de legajos (simulada)", "Digitalización de legajos del personal", "ACT-INF-004", "2023-03-01", "2023-12-15",
     "Contrato con cláusulas de confidencialidad y encargo (2023-02)", "Terminado; devolución y borrado certificados", "Arequipa"),
]
CORRESPONSABLES = [("COR-01", "Universidad socia simulada", "Proyecto de investigación conjunto 2023–2026", "ACT-INF-007", "2023-05-02",
                    "Acuerdo de corresponsabilidad: cada parte atiende las solicitudes de sus participantes; la UNSA custodia los datos")]
CONVENIOS = [  # la UNSA como encargada (A.2): institución, desde, instrucciones documentadas, conservación, subcontratistas
    ("CNV-01", "Institución en convenio simulada 1", "2019-03-01", "Instrucciones anexas al convenio (2019; actualizadas 2024)", "Devolver resultados y borrar en 30 días", "Ninguno"),
    ("CNV-02", "Institución en convenio simulada 2", "2022-03-01", "Instrucciones anexas al convenio (2022)", "Borrar al año", "Ninguno"),
    ("CNV-03", "Institución en convenio simulada 3", "2025-08-01", "Instrucciones anexas al convenio (2025)", "Devolver resultados y borrar en 30 días", "Ninguno"),
]

# ------------------------------------------------------------------------------------------------ avisos de privacidad
AVISOS = [  # (código, RAT, dónde se muestra, versión vigente, falta)
    ("AV-01", "RAT-01", "Formulario de inscripción del postulante", "3.0 (2025-06-16)", ""),
    ("AV-02", "RAT-02", "Matrícula en línea", "3.0 (2025-06-16)", ""),
    ("AV-03", "RAT-03", "Ficha de bienestar y consentimiento expreso", "3.0 (2025-06-16)", ""),
    ("AV-04", "RAT-04", "Legajo del trabajador", "3.0 (2025-06-16)", ""),
    ("AV-05", "RAT-05", "Primer ingreso a las aulas virtuales", "3.0 (2025-06-16)", ""),
    ("AV-06", "RAT-06", "Registro en la bolsa de trabajo", "3.0 (2025-06-16)", "plazo de conservación"),  # S-08
    ("AV-07", "RAT-07", "Lo entrega la institución en convenio (responsable)", "—", "no aplica (la UNSA es encargada)"),
    ("AV-08", "RAT-08", "Consentimiento del participante de investigación", "3.0 (2025-06-16)", ""),
]
ELEMENTOS_AVISO = ["identidad y contacto del responsable", "finalidad", "base legal", "destinatarios y transferencias",
                   "plazo de conservación", "derechos ARCO-P y cómo ejercerlos", "consecuencias de no dar los datos"]

# ------------------------------------------------------------------------------------------------ eliminaciones (A.1.4.9)
ELIMINACIONES = [  # (fecha, activo, qué, método, acta)
    ("2024-03-15", "ACT-INF-001", "Expedientes de admisión 2018", "Destrucción certificada y borrado seguro", "Acta de eliminación simulada 01-2024"),
    ("2025-03-14", "ACT-INF-001", "Expedientes de admisión 2019", "Destrucción certificada y borrado seguro", "Acta de eliminación simulada 01-2025"),
    ("2025-05-02", "ACT-SRV-001", "Datos de aulas virtuales del proveedor A", "Borrado por el proveedor", "Constancia del proveedor A"),
    ("2026-03-13", "ACT-INF-001", "Expedientes de admisión 2020", "Destrucción certificada y borrado seguro", "Acta de eliminación simulada 01-2026"),
    ("2026-03-20", "ACT-INF-003", "Fichas de bienestar de egresados 2022", "Destrucción certificada", "Acta de eliminación simulada 02-2026"),
    ("2026-07-30", "ACT-INF-006", "Notas del examen de junio (institución en convenio 1)", "Borrado tras la devolución", "Constancia de devolución CNV-01"),
]

# ------------------------------------------------------------------------------------------------ consentimientos y ARCO-P (deterministas)
_R = random.Random(27701)
_TRAT = {"ACT-INF-003": ("Bienestar universitario: becas, comedor y atención médica", "Salud y socioeconómicos", "Consentimiento expreso por escrito", "AV-03"),
         "ACT-INF-005": ("Bolsa de trabajo: difusión del CV a empleadores", "Empleabilidad", "Consentimiento", "AV-06"),
         "ACT-INF-007": ("Participación en investigaciones", "Investigación", "Consentimiento", "AV-08"),
         "ACT-SRV-003": ("Telepsicología: atención psicológica a distancia", "Salud mental", "Consentimiento expreso", "AV-03")}


def _consentimientos():
    out, n = [], 0
    plan = [("ACT-INF-003", y, k) for y, k in ((2023, 4), (2024, 5), (2025, 6), (2026, 10))] + \
           [("ACT-INF-005", y, k) for y, k in ((2024, 4), (2025, 5), (2026, 6))] + \
           [("ACT-INF-007", y, k) for y, k in ((2023, 2), (2024, 2), (2025, 3), (2026, 3))] + [("ACT-SRV-003", 2026, 4)]
    for activo, y, k in plan:
        for i in range(k):
            n += 1
            mes = 3 + (i * 7 // max(k, 1)) if y < 2026 else 3 + (i * 6 // max(k, 1))
            f = date(y, mes, 4 + (n * 3) % 22).isoformat()
            if activo == "ACT-SRV-003" and f < "2026-04-06":
                f = (date(2026, 4, 6) + timedelta(days=7 * i)).isoformat()
            metodo = "P" if activo == "ACT-INF-003" else ("W" if activo == "ACT-INF-005" else "D")
            sin_evid = activo == "ACT-INF-003" and y == 2026 and i in (1, 4, 6, 8)  # S-15
            revoc = (activo == "ACT-INF-005" and n % 5 == 0)
            out.append(dict(code=f"C-{n:03d}", activo=activo, subject=f"TIT-{n:04d}", name=f"Titular simulado {n:04d}",
                            email=f"titular{n:04d}@unsa-simulada.example", fecha=f, metodo=metodo,
                            evidencia=None if sin_evid else ("A" if metodo != "W" else "U"),
                            obs="Registrado por teléfono; el formulario firmado no se adjuntó" if sin_evid else "",
                            estado="R" if revoc else "O",
                            revocado=(date.fromisoformat(f) + timedelta(days=60)).isoformat() if revoc else None))
    return out


CONSENTIMIENTOS = _consentimientos()

ARCO_TOTALES = {2022: 15, 2023: 20, 2024: 25, 2025: 33, 2026: 32}  # OBJ-1 (SIM-PIMS-06): 93 %, 95 %, 96 %, 97 %, 97 % al T3
FUERA_DE_PLAZO = {(2022, 3), (2023, 5), (2024, 9), (2025, 7), (2026, 4)}  # uno por año, con ampliación comunicada
_DERECHOS = "AARRCOAPRA"


FERIADOS = {"01-01", "05-01", "06-07", "06-29", "07-23", "07-28", "07-29", "08-06", "08-30", "10-08", "11-01", "12-08", "12-09", "12-25"}


def _semana_santa(anio):
    """Jueves y Viernes Santo (feriados nacionales), a partir del domingo de Pascua (algoritmo de Gauss/Meeus)."""
    a, b, c = anio % 19, anio // 100, anio % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    l = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7  # noqa: E741
    m = (a + 11 * h + 22 * l) // 451
    pascua = date(anio, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)
    return {pascua - timedelta(days=3), pascua - timedelta(days=2)}


def _habil(d, n):
    """Suma n días hábiles: sin sábados, domingos, feriados nacionales fijos ni Jueves y Viernes Santo."""
    while n:
        d += timedelta(days=1)
        if d.weekday() < 5 and d.strftime("%m-%d") not in FERIADOS and d not in _semana_santa(d.year):
            n -= 1
    return d


def _arco():
    out, rr = [], random.Random(29733)
    for y, k in ARCO_TOTALES.items():
        for i in range(k):
            pend = y == 2026 and i >= k - 2
            if pend:  # recibidas poco antes del corte; dentro del plazo al 2026-10-15
                recibido = date(2026, 10, 5 + (i - (k - 2)))
            elif y == 2026:
                recibido = date(2026, 1 + (i * 9) // (k - 2), 3 + rr.randrange(22))
            else:
                recibido = date(y, 1 + (i * 12) // k, 3 + rr.randrange(24))
            der = _DERECHOS[(i + y) % len(_DERECHOS)]
            habiles = 13 if (y, i) in FUERA_DE_PLAZO else rr.choice([4, 6, 7, 8, 9, 9, 10])
            resp = _habil(recibido, habiles)
            trat = ["Matrícula y registro académico", "Admisión", "Bolsa de trabajo", "Gestión de personal", "Bienestar universitario"][(i + y) % 5]
            nota = {"A": "Se informó al titular qué datos se tratan y con qué finalidad",  # S-09: sin copia
                    "R": "Datos corregidos en el sistema", "C": "Datos suprimidos (salvo los de conservación legal)",
                    "O": "Se dejó de tratar los datos para la finalidad objetada", "P": "Datos transmitidos a la institución indicada por el titular"}[der]
            out.append(dict(code=f"ARCO-{y}-{i + 1:04d}", canal="WEFWE"[i % 5], derecho=der, tratamiento=trat,
                            recibido=recibido.isoformat(), respuesta=None if pend else resp.isoformat(),
                            habiles=None if pend else habiles, estado="P" if pend else "A",
                            nota="En proceso" if pend else nota, n=len(out) + 1))
    # S-09 visible: un titular pidió copia y solo se le informó
    c = next(x for x in out if x["code"] == "ARCO-2026-0003")
    c.update(derecho="A", nota="El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)")
    return out


ARCO = _arco()


def huella(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()
