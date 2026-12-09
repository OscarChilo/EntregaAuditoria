"""Datos de la simulación 2019–2026 del PIMS de la UNSA (paso D). DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.

Única fuente de verdad de la historia: auditorías, hallazgos, acciones, versiones de documentos, incidentes,
capacitaciones y riesgos. La leen:
  * generar_BD-PIMS-UNSA_simulacion_2019-2026.py  → .sql para la BD-PIMS-UNSA y clave de evaluación multianual;
  * el generador de documentos SIM-PIMS por versión (paso D, segunda parte).

Hechos normativos usados para las fechas (fuentes en InformeInformacion/ o verificados):
  ISO/IEC 27701:2019 (2019-08) · ISO/IEC 27001:2022 (2022-10) · ISO/IEC 27701:2025 (2025-10, «segunda edición 2025-10»)
  · ISO 19011:2026 (2026-05) · D.S. N.° 016-2024-JUS (publicado 2024-11-30, vigente 2025-03-30).
Consecuencia: las auditorías de 2019 a 2025 usan ISO/IEC 27701:2019; la externa de 2025 solo verifica la transición;
la primera auditoría con ISO/IEC 27701:2025 es AUD-2026-001 (la ejecuta el Agente de Auditoría).

Convenciones: bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md (C1–C8).
Personas: ids de BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv (paso C). En los textos libres solo hay cargos (C8).
"""

E19, E25 = "ISO/IEC 27701:2019", "ISO/IEC 27701:2025"
I13, I22 = "ISO/IEC 27001:2013", "ISO/IEC 27001:2022"
LEY, DOCI, SEG = "Ley N.° 29733", "Documento interno", "Seguimiento ISO 19011 6.7"


def it(proceso, norma, codigo, requisito, evidencia):
    return {"proceso": proceso, "norma": norma, "codigo": codigo, "requisito": requisito, "evidencia": evidencia}


def seg(hal, codigo, resumen, evidencia, proceso="Gestión del PIMS"):
    return {"proceso": proceso, "norma": SEG, "codigo": codigo, "requisito": f"Verificación de {hal}: {resumen}",
            "evidencia": evidencia, "verifica": hal}


def hal(codigo, clas, item, texto, acciones, reabre=None):
    return {"hal": codigo, "clas": clas, "item": item, "texto": texto, "reabre": reabre,
            "acciones": [dict(zip(("texto", "responsable", "plazo", "estado", "avance", "cierre"), a)) for a in acciones]}


PMS, ADM, SAC, BIE, EGR, INV, TDA, IDI, PER, TI = (
    "Gestión del PIMS", "Admisión", "Matrícula y registro académico", "Bienestar y salud universitaria",
    "Seguimiento de egresados", "Gestión de la investigación", "Trámite documentario y atención de solicitudes ARCO-P",
    "Enseñanza de idiomas (Centro de Idiomas)", "Gestión del personal", "Gestión de tecnologías de la información y seguridad")

CRIT_C1 = "ISO/IEC 27701:2019 + ISO/IEC 27001:2013; Ley N.° 29733 y D.S. N.° 003-2013-JUS; ISO 19011:2018 como guía"
CRIT_C2 = "ISO/IEC 27701:2019 + ISO/IEC 27001:2022 (transición); Ley N.° 29733 y D.S. N.° 003-2013-JUS; ISO 19011:2018 como guía"
CRIT_25 = ("ISO/IEC 27701:2019 + ISO/IEC 27001:2022; Ley N.° 29733 y D.S. N.° 016-2024-JUS (vigente desde 2025-03-30); "
           "ISO 19011:2018 como guía")

# ---------------------------------------------------------------------------------------------------------------
# Auditorías (C1). lider/equipo = ids de usuario; areas = códigos de unidad (el nombre sale según el año).
# ---------------------------------------------------------------------------------------------------------------
AUDITORIAS = [
    {"codigo": "AUD-2019-001", "tipo": "I", "inicio": "2019-10-14", "fin": "2019-10-25", "metodo": "Documental + entrevistas",
     "lider": 6, "equipo": [7], "areas": ["OTI", "ADM", "EGR", "RRHH", "SG"], "criterios": CRIT_C1,
     "objetivo": "Verificar la conformidad del PIMS recién implementado con ISO/IEC 27701:2019 antes de la auditoría externa de extensión de la certificación.",
     "alcance": "Gestión del PIMS, Admisión, Seguimiento de egresados, Gestión del personal y Trámite; cl. 5 de ISO/IEC 27701:2019 (cl. 4–10 de ISO/IEC 27001) y controles A.7",
     "items": [
         it(PMS, E19, "4.1", "Determinar las cuestiones internas y externas pertinentes para la privacidad", "[CUMPLE] SIM-PIMS-01 v1.00 §2: cuestiones internas y externas determinadas, incluida la Ley N.° 29733."),
         it(PMS, E19, "P-4.1.a", "Determinar si la organización actúa como responsable o como encargada del tratamiento", "[CUMPLE] SIM-PIMS-01 v1.00 §3: responsable en todos los procesos; el Centro de Idiomas actúa como encargado."),
         it(PMS, E19, "6.1.2.c", "Analizar y valorar los riesgos de privacidad", "[CUMPLE] SIM-PIMS-04 v1.00 §4 y periodo de riesgos 2019 (core_riskperiod «Periodo de evaluación 2019»)."),
         it(EGR, E19, "A.7.4.7", "Conservar la IIP solo durante el tiempo necesario para su finalidad", "[NO CUMPLE] SIM-PIMS-09 v1.00, fila RAT-06 (bolsa de trabajo): la columna «Conservación» está vacía."),
         it(ADM, E19, "A.7.2.1", "Identificar y documentar la finalidad del tratamiento", "[CUMPLE] SIM-PIMS-09 v1.00, fila RAT-01: finalidad «selección de postulantes»."),
         it(PMS, E19, "9.2.2", "Definir los criterios del programa de auditoría y priorizar según los riesgos", "[PARCIAL] SIM-PIMS-12 v1.00 §2: el programa fija una auditoría anual, pero no prioriza los procesos según los riesgos de privacidad."),
         it(PMS, E19, "7.5.2", "Identificar, revisar y aprobar la información documentada", "[PARCIAL] SIM-PIMS-08 v1.00 §3: los documentos tienen código y versión, pero no historial de cambios."),
         it(PER, I13, "A.7.2.2", "Concienciación, educación y formación en seguridad de la información", "[CUMPLE] SIM-PIMS-07 v1.00 §3: inducción en privacidad 2019 (core_training TRN-2019-01)."),
         it(TDA, DOCI, "SIM-10 §4", "Responder las solicitudes ARCO-P dentro del plazo del procedimiento", "[CUMPLE] SIM-PIMS-10 v1.00 §4: muestra de 6 solicitudes de 2019, todas atendidas en plazo."),
     ],
     "hallazgos": [
         hal("HAL-2019-001", "O", 4, "El registro de actividades de tratamiento no fija el plazo de conservación de los datos de la bolsa de trabajo (RAT-06).",
             [("Definir y registrar el plazo de conservación de RAT-06 y revisar el resto del registro.", "Directora Universitaria de Desarrollo Estudiantil", "2020-03-31", "C", 100, "2020-03-20")]),
         hal("HAL-2019-002", "O", 6, "El programa de auditoría no prioriza los procesos según los riesgos de privacidad ni los resultados de auditorías previas.",
             [("Incorporar criterios de priorización por riesgo en el programa de auditoría 2020.", "Jefa de la Oficina Universitaria de Calidad", "2020-06-30", "C", 100, "2020-05-15")]),
         hal("HAL-2019-003", "M", 7, "Conviene registrar el historial de cambios en cada documento del PIMS para facilitar su revisión.",
             [("Agregar una tabla de historial de cambios a la plantilla de documentos del PIMS.", "Jefe de la OUIS (coordinador del PIMS)", "2020-06-30", "C", 100, "2020-07-10")]),
     ]},

    {"codigo": "AUD-2019-002", "tipo": "E", "inicio": "2019-11-18", "fin": "2019-11-22", "metodo": "Presencial (organismo de certificación simulado)",
     "lider": 25, "equipo": [], "areas": ["RECT", "OTI", "BIE", "AJ", "CAL"], "criterios": CRIT_C1,
     "objetivo": "Auditoría de extensión de la certificación del SGSI (ISO/IEC 27001:2013) al PIMS según ISO/IEC 27701:2019 (simulada).",
     "alcance": "Todo el alcance del PIMS (SIM-PIMS-01 v1.00); muestreo de Gestión del PIMS y Bienestar",
     "items": [
         it(PMS, E19, "P-5.3.b", "Asignar la responsabilidad de asegurar la conformidad del PIMS y la protección de la privacidad", "[NO CUMPLE] SIM-PIMS-03 v1.00 §2: la coordinación del PIMS recae en el jefe de la OUIS, que también implementa los controles técnicos; no hay un responsable designado para la protección de datos."),
         it(BIE, E19, "A.7.2.5", "Evaluación de impacto en la privacidad", "[NO CUMPLE] No hay evaluación de impacto para el tratamiento de datos de salud (SIM-PIMS-09 v1.00, fila RAT-03)."),
         it(PMS, E19, "6.1.3.d", "Declaración de aplicabilidad con los controles justificados", "[CUMPLE] SIM-PIMS-05 v1.00 §5."),
         it(PMS, E19, "9.3.1", "Revisión del PIMS por la alta dirección a intervalos planificados", "[CUMPLE] SIM-PIMS-13 v1.00: revisión por la dirección del 2019-11-08."),
         it(PMS, E19, "9.2.1", "Programa de auditoría interna implementado", "[CUMPLE] AUD-2019-001 cerrada con 3 hallazgos y planes de acción (core_audit)."),
     ],
     "hallazgos": [
         hal("HAL-2019-E01", "N", 1, "No hay un responsable designado de la protección de datos personales; quien coordina el PIMS también implementa los controles técnicos.",
             [("Designar mediante resolución un responsable de protección de datos personales independiente de la OUIS.", "Rector", "2020-06-30", "P", 30, None)]),
         hal("HAL-2019-E02", "O", 2, "El tratamiento de datos de salud de Bienestar no tiene evaluación de impacto en la privacidad.",
             [("Elaborar la evaluación de impacto del tratamiento de datos de salud de Bienestar.", "Subdirectora de Bienestar Universitario", "2020-09-30", "C", 100, "2020-09-15")]),
     ]},

    {"codigo": "AUD-2020-001", "tipo": "I", "inicio": "2020-10-05", "fin": "2020-10-16", "metodo": "Remota (emergencia sanitaria)",
     "lider": 6, "equipo": [7], "areas": ["OTI", "AJ", "BIE", "SG", "EGR"], "criterios": CRIT_C1,
     "objetivo": "Verificar el cierre de los hallazgos de 2019 y los cambios del PIMS por el trabajo remoto.",
     "alcance": "Gestión del PIMS, Bienestar, Egresados, Trámite y TI; seguimiento de HAL-2019-001 a HAL-2019-E02",
     "items": [
         seg("HAL-2019-001", "A.7.4.7", "plazo de conservación de RAT-06", "[EFICAZ] SIM-PIMS-09 v1.20, fila RAT-06: conservación «5 años desde el último contacto»; las demás filas también tienen plazo.", EGR),
         seg("HAL-2019-002", "9.2.2", "priorización del programa por riesgo", "[EFICAZ] SIM-PIMS-12 v1.10 §2: el programa 2020 prioriza los procesos según los riesgos de privacidad."),
         seg("HAL-2019-003", "7.5.2", "historial de cambios", "[EFICAZ] SIM-PIMS-08 v1.10 §3: la plantilla incluye historial de cambios y los documentos de 2020 lo usan."),
         seg("HAL-2019-E01", "P-5.3.b", "responsable de protección de datos", "[NO EFICAZ] Acción al 30 %, vencida el 2020-06-30: no se emitió la resolución de designación; SIM-PIMS-03 v1.00 sigue sin cambios."),
         seg("HAL-2019-E02", "A.7.2.5", "evaluación de impacto de Bienestar", "[EFICAZ] SIM-PIMS-04 v1.10, anexo 1: evaluación de impacto del tratamiento de datos de salud, aprobada el 2020-09-15.", BIE),
         it(TI, E19, "A.7.2.6", "Contratos con los encargados del tratamiento", "[NO CUMPLE] La plataforma de aulas virtuales adoptada en 2020-04 trata datos de estudiantes y docentes en servidores fuera del país sin contrato de encargo (SIM-PIMS-05 v1.10 §3, riesgo R-03 del periodo 2020)."),
         it(TDA, DOCI, "SIM-10 §4", "Responder las solicitudes ARCO-P dentro del plazo del procedimiento", "[PARCIAL] Muestra de 11 solicitudes de 2020: 3 respondidas fuera del plazo de SIM-PIMS-10 v1.00 §4."),
         it(PMS, E19, "6.1.2.c", "Analizar y valorar los riesgos de privacidad", "[CUMPLE] SIM-PIMS-05 v1.10 §2: riesgos del trabajo remoto evaluados en el periodo 2020."),
         it(PER, I13, "A.7.2.2", "Concienciación, educación y formación en seguridad de la información", "[CUMPLE] Curso virtual «Teletrabajo seguro» (core_training TRN-2020-01) y SIM-PIMS-07 v1.10 §3."),
     ],
     "hallazgos": [
         hal("HAL-2020-001", "N", 4, "Sigue sin designarse un responsable de protección de datos; la resolución se postergó por la emergencia sanitaria.",
             [("Emitir la resolución de designación del responsable de protección de datos personales.", "Rector", "2021-06-30", "P", 50, None)], reabre="HAL-2019-E01"),
         hal("HAL-2020-002", "N", 6, "La plataforma de aulas virtuales trata datos personales fuera del país sin contrato de encargo ni cláusulas de transferencia.",
             [("Suscribir con el proveedor de aulas virtuales un contrato de encargo con cláusulas de protección de datos y de transferencia internacional.", "Jefa de la Oficina Universitaria de Asesoría Legal", "2021-03-31", "C", 100, "2021-03-30")]),
         hal("HAL-2020-003", "O", 7, "Tres de once solicitudes ARCO-P de la muestra se respondieron fuera del plazo del procedimiento.",
             [("Implementar alertas de vencimiento de plazo en el registro de solicitudes ARCO-P.", "Responsable de trámite documentario (Secretaría General)", "2021-03-31", "C", 100, "2021-02-26")]),
     ]},

    {"codigo": "AUD-2021-001", "tipo": "I", "inicio": "2021-10-04", "fin": "2021-10-15", "metodo": "Mixta (remota y presencial)",
     "lider": 6, "equipo": [7], "areas": ["OTI", "AJ", "SG", "RECT", "ADM"], "criterios": CRIT_C1,
     "objetivo": "Verificar el cierre de los hallazgos de 2020 y la seguridad de los accesos remotos.",
     "alcance": "Gestión del PIMS, TI, Trámite y Admisión; seguimiento de HAL-2020-001 a HAL-2020-003",
     "items": [
         seg("HAL-2020-001", "P-5.3.b", "responsable de protección de datos", "[NO EFICAZ] Acción al 50 %, vencida el 2021-06-30: la designación se aplazó hasta la reorganización del ROF; SIM-PIMS-03 v1.00 sigue igual."),
         seg("HAL-2020-002", "A.7.2.6", "contrato de encargo de aulas virtuales", "[NO EFICAZ] La adenda firmada el 2021-03-30 cubre solo los cursos de la Escuela de Posgrado; las facultades siguen sin cobertura (SIM-PIMS-05 v1.20 §3).", TI),
         seg("HAL-2020-003", "SIM-10 §4", "plazos de ARCO-P", "[EFICAZ] SIM-PIMS-10 v1.10 §4: alertas de vencimiento; muestra de 12 solicitudes de 2021, todas en plazo.", TDA),
         it(TI, I13, "A.9.4.2", "Procedimiento de inicio de sesión seguro", "[PARCIAL] Incidente INC-2021-002 (phishing a un trabajador de la OUIS): el acceso al sistema académico usa solo contraseña."),
         it(PMS, E19, "9.3.2.b", "La revisión por la dirección considera los cambios internos y externos", "[NO CUMPLE] SIM-PIMS-13 v1.10 (acta 2020): no analiza el paso al trabajo remoto ni el uso de servicios en la nube."),
         it(ADM, E19, "A.7.2.1", "Identificar y documentar la finalidad del tratamiento", "[CUMPLE] SIM-PIMS-09 v1.20, fila RAT-01: la admisión virtual 2021 mantiene la finalidad declarada."),
         it(PMS, E19, "6.2.b", "Objetivos de privacidad medibles y con seguimiento", "[CUMPLE] SIM-PIMS-06 v1.20 §2."),
     ],
     "hallazgos": [
         hal("HAL-2021-001", "N", 1, "La responsabilidad de la protección de datos sigue sin asignarse por tercer año; la función depende de la reorganización del ROF.",
             [("Incluir la función de protección de datos en el ROF 2022 y designar un oficial de datos personales mientras se crea la unidad.", "Rectora", "2022-07-31", "C", 100, "2022-07-01")], reabre="HAL-2020-001"),
         hal("HAL-2021-002", "N", 2, "El contrato de encargo con el proveedor de aulas virtuales no cubre a las facultades.",
             [("Extender la adenda de encargo a todas las facultades.", "Jefa de la Oficina Universitaria de Asesoría Legal", "2022-06-30", "P", 50, None)], reabre="HAL-2020-002"),
         hal("HAL-2021-003", "M", 4, "Conviene usar doble factor de autenticación para el personal con acceso al sistema académico.",
             [("Evaluar la implementación del doble factor de autenticación en el sistema académico.", "Jefe de la OUIS", "2022-09-30", "C", 100, "2022-09-15")]),
         hal("HAL-2021-004", "O", 5, "La revisión por la dirección de 2020 no consideró los cambios por el trabajo remoto ni el uso de servicios en la nube.",
             [("Incluir en la agenda de la revisión por la dirección los cambios internos y externos del periodo.", "Jefe de la OUIS (coordinador del PIMS)", "2021-12-31", "C", 100, "2021-12-10")]),
     ]},

    {"codigo": "AUD-2022-001", "tipo": "I", "inicio": "2022-09-12", "fin": "2022-09-23", "metodo": "Presencial",
     "lider": 6, "equipo": [7], "areas": ["OTI", "AJ", "SG", "ADM", "BIE", "CPBS"], "criterios": CRIT_C1,
     "objetivo": "Verificar el PIMS tras la reorganización del ROF 2022 y el encargo de la función de protección de datos.",
     "alcance": "Gestión del PIMS, TI, Bienestar y Enseñanza de idiomas (rol de encargado); seguimiento de HAL-2021-001 a HAL-2021-004",
     "items": [
         seg("HAL-2021-001", "P-5.3.b", "designación del oficial de datos personales", "[EFICAZ] SIM-PIMS-03 v2.00 §2 y Resolución Rectoral simulada N.° 0915-2022-R (2022-07-01): oficial de datos personales por encargo en la Secretaría General."),
         seg("HAL-2021-002", "A.7.2.6", "adenda de encargo de aulas virtuales", "[NO EFICAZ] Acción al 50 %, vencida el 2022-06-30: 6 de 14 facultades siguen sin adenda (SIM-PIMS-05 v2.00 §3).", TI),
         seg("HAL-2021-003", "A.9.4.2", "evaluación del doble factor", "[EFICAZ] La OTI evaluó el doble factor (informe del 2022-09-15); el comité decidió postergarlo por presupuesto.", TI),
         seg("HAL-2021-004", "9.3.2.b", "cambios en la revisión por la dirección", "[EFICAZ] SIM-PIMS-13 v1.20 (acta 2021) §3.2: analiza los cambios internos y externos del periodo."),
         it(PMS, E19, "7.1", "Determinar y proporcionar los recursos necesarios para el PIMS", "[PARCIAL] SIM-PIMS-03 v2.00 §2: el oficial de datos personales ejerce por encargo, a tiempo parcial, sin personal ni presupuesto asignados."),
         it(IDI, E19, "B.8.2.1", "Acuerdo con el cliente cuando la organización actúa como encargada", "[CUMPLE] SIM-PIMS-01 v2.00 §3: los convenios del Centro de Idiomas incluyen cláusulas de encargo."),
         it(BIE, E19, "A.7.2.5", "Evaluación de impacto en la privacidad", "[CUMPLE] SIM-PIMS-04 v2.00, anexo 1: evaluación de impacto de Bienestar actualizada en 2022."),
         it(PMS, E19, "6.1.3.e", "Formular e implementar el plan de tratamiento de riesgos", "[CUMPLE] SIM-PIMS-05 v2.00 §3."),
     ],
     "hallazgos": [
         hal("HAL-2022-001", "N", 2, "Seis de catorce facultades siguen sin la cobertura del contrato de encargo de aulas virtuales.",
             [("Completar la adenda de encargo para las seis facultades pendientes.", "Jefa de la Oficina de Asesoría Jurídica", "2023-06-30", "C", 100, "2023-06-20")], reabre="HAL-2021-002"),
         hal("HAL-2022-002", "O", 5, "La función de protección de datos se ejerce por encargo, a tiempo parcial y sin recursos propios.",
             [("Asignar horas, personal y presupuesto a la función de protección de datos o proponer la creación de una unidad.", "Director General de Administración", "2023-12-31", "P", 70, None)]),
     ]},

    {"codigo": "AUD-2022-002", "tipo": "E", "inicio": "2022-11-14", "fin": "2022-11-18", "metodo": "Presencial (organismo de certificación simulado)",
     "lider": 26, "equipo": [], "areas": ["RECT", "OTI", "OTI-INF", "AJ", "SG", "PLAN"], "criterios": CRIT_C1,
     "objetivo": "Recertificación del SGSI y del PIMS, ciclo 2 (simulada).",
     "alcance": "Todo el alcance del PIMS (SIM-PIMS-01 v2.00); muestreo de Gestión del PIMS y TI",
     "items": [
         it(TI, I13, "A.16.1.1", "Responsabilidades y procedimientos de gestión de incidentes", "[PARCIAL] SIM-PIMS-11 v2.00 §4: el procedimiento describe las etapas, pero no asigna responsables ni plazos de atención por severidad."),
         it(PMS, E19, "P-9.1.a", "Evaluar el desempeño en privacidad y la eficacia del PIMS", "[PARCIAL] SIM-PIMS-06 v2.00 §3: los indicadores de privacidad no tienen línea base."),
         it(PMS, E19, "P-5.3.b", "Asignar la responsabilidad de asegurar la conformidad del PIMS", "[CUMPLE] SIM-PIMS-03 v2.00 §2: oficial de datos personales por encargo."),
         it(PMS, E19, "10.2.d", "Conservar información documentada de las no conformidades y acciones", "[CUMPLE] SIM-PIMS-14 v1.20: registro con el seguimiento de los hallazgos de 2019 a 2021."),
         it(PMS, I22, "6.1.3.d", "Plan de transición de la declaración de aplicabilidad a ISO/IEC 27001:2022", "[SIN EVIDENCIA] No hay plan de transición a la edición 2022, publicada en 2022-10."),
     ],
     "hallazgos": [
         hal("HAL-2022-E01", "O", 1, "El procedimiento de incidentes no asigna responsables por etapa ni plazos de atención por severidad.",
             [("Asignar responsables por etapa y plazos de atención por severidad en el procedimiento de incidentes.", "Jefe de la Unidad de Infraestructura Tecnológica y Soporte Técnico", "2023-06-30", "C", 100, "2023-04-28")]),
         hal("HAL-2022-E02", "M", 2, "Conviene fijar la línea base de los indicadores de privacidad para evaluar las tendencias.",
             [("Establecer la línea base de los indicadores de privacidad.", "Jefa de la Oficina de Planeamiento, Presupuesto y Modernización", "2023-12-31", "C", 100, "2023-11-30")]),
         hal("HAL-2022-E03", "M", 5, "Conviene planificar la transición de la declaración de aplicabilidad a ISO/IEC 27001:2022.",
             [("Elaborar el plan de transición de la declaración de aplicabilidad a ISO/IEC 27001:2022.", "Jefe de la OTI", "2023-12-31", "C", 100, "2023-08-31")]),
     ]},

    {"codigo": "AUD-2023-001", "tipo": "I", "inicio": "2023-09-11", "fin": "2023-09-22", "metodo": "Presencial",
     "lider": 6, "equipo": [7], "areas": ["OTI", "AJ", "RRHH", "BIE", "ADM", "PLAN"], "criterios": CRIT_C2,
     "objetivo": "Verificar el cierre de los hallazgos de 2022 y la competencia del personal.",
     "alcance": "Gestión del PIMS, TI, Personal, Bienestar y Admisión; seguimiento de HAL-2022-001, HAL-2022-002 y HAL-2022-E01 a E03",
     "items": [
         seg("HAL-2022-001", "A.7.2.6", "adendas de las seis facultades", "[EFICAZ] SIM-PIMS-05 v2.10 §3: adendas de encargo firmadas con las 14 facultades.", TI),
         seg("HAL-2022-002", "7.1", "recursos de la función de protección de datos", "[EN PLAZO] Acción al 40 %, plazo 2023-12-31: se solicitó presupuesto para una unidad de protección de datos."),
         seg("HAL-2022-E01", "A.16.1.1", "responsables y plazos en incidentes", "[EFICAZ] SIM-PIMS-11 v2.10 §4: responsables por etapa y plazos por severidad (crítica 4 h, alta 24 h, media 72 h).", TI),
         seg("HAL-2022-E02", "P-9.1.a", "línea base de indicadores", "[EN PLAZO] Acción al 60 %, plazo 2023-12-31."),
         seg("HAL-2022-E03", "6.1.3.d", "transición a ISO/IEC 27001:2022", "[EFICAZ] SIM-PIMS-05 v2.10 §5: declaración de aplicabilidad con los controles de ISO/IEC 27001:2022."),
         it(PER, E19, "7.2.b", "Asegurar la competencia y evaluar la eficacia de las acciones de formación", "[PARCIAL] SIM-PIMS-07 v2.00 §3: solo se registra la asistencia; no se evalúa si las capacitaciones lograron la competencia."),
         it(BIE, E19, "A.7.4.8", "Eliminar la IIP cuando ya no es necesaria", "[NO CUMPLE] Visita a la Unidad de Salud y Psicopedagogía: fichas socioeconómicas en papel de 2015 a 2018 con plazo vencido, sin eliminación ni acta."),
         it(ADM, E19, "A.7.2.2", "Identificar la base legal del tratamiento", "[CUMPLE] SIM-PIMS-09 v2.00, fila RAT-01."),
         it(TI, I22, "5.24", "Planificar y preparar la gestión de incidentes", "[CUMPLE] Incidentes de 2023 atendidos en plazo (core_incident INC-2023-001 e INC-2023-002)."),
     ],
     "hallazgos": [
         hal("HAL-2023-001", "O", 6, "No se evalúa la eficacia de las capacitaciones del PIMS; solo se registra la asistencia.",
             [("Incorporar un examen con nota mínima en las capacitaciones del PIMS y evaluar sus resultados.", "Jefe de la Unidad de Recursos Humanos", "2024-03-31", "C", 100, "2024-03-15")]),
         hal("HAL-2023-002", "N", 7, "Bienestar conserva fichas socioeconómicas en papel con plazo vencido, sin eliminación ni resguardo.",
             [("Inventariar las fichas en papel, eliminar las vencidas con acta y resguardar las vigentes.", "Jefa de la Unidad de Salud y Psicopedagogía", "2024-06-30", "C", 100, "2024-06-28")]),
     ]},

    {"codigo": "AUD-2024-001", "tipo": "I", "inicio": "2024-09-09", "fin": "2024-09-20", "metodo": "Presencial",
     "lider": 6, "equipo": [8], "areas": ["OTI", "SG-TDA", "RRHH", "BIE", "INV", "DIGA"], "criterios": CRIT_C2,
     "objetivo": "Verificar el cierre de los hallazgos de 2023 y los cambios tecnológicos del periodo.",
     "alcance": "Gestión del PIMS, TI, Personal, Bienestar, Investigación y Trámite; seguimiento de HAL-2022-002, HAL-2022-E02, HAL-2023-001 y HAL-2023-002",
     "items": [
         seg("HAL-2022-002", "7.1", "recursos de la función de protección de datos", "[NO EFICAZ] Acción al 70 %, vencida el 2023-12-31: no se creó la unidad y el encargo sigue a tiempo parcial."),
         seg("HAL-2022-E02", "P-9.1.a", "línea base de indicadores", "[EFICAZ] SIM-PIMS-06 v2.20 §3: indicadores con línea base 2023."),
         seg("HAL-2023-001", "7.2.b", "eficacia de las capacitaciones", "[EFICAZ] SIM-PIMS-07 v2.10 §3: examen con nota mínima de 70 en los cursos de 2024 (core_training TRN-2024-01 a TRN-2024-03).", PER),
         seg("HAL-2023-002", "A.7.4.8", "fichas en papel de Bienestar", "[EFICAZ] Acta de eliminación de las fichas de 2015 a 2018 (2024-06-28) y archivador con llave; muestra conforme.", BIE),
         it(TI, E19, "8.2", "Valorar los riesgos de privacidad cuando ocurren cambios importantes", "[NO CUMPLE] El correo institucional se migró a un servicio en la nube en 2024-03 sin reevaluar los riesgos de privacidad (SIM-PIMS-04 v2.00; el periodo de riesgos 2024 no incluye el correo)."),
         it(INV, E19, "A.7.2.2", "Identificar la base legal del tratamiento", "[CUMPLE] SIM-PIMS-09 v2.00, fila RAT-08: consentimiento de los participantes de las investigaciones."),
         it(TDA, DOCI, "SIM-10 §4", "Responder las solicitudes ARCO-P dentro del plazo del procedimiento", "[CUMPLE] Muestra de 15 solicitudes de 2024, todas en plazo (SIM-PIMS-10 v2.00 §4)."),
     ],
     "hallazgos": [
         hal("HAL-2024-001", "O", 1, "La función de protección de datos sigue sin recursos propios dos años después del encargo.",
             [("Crear la Oficina de Protección de Datos Personales y designar a su jefe como oficial de datos personales.", "Rectora", "2025-06-30", "C", 100, "2025-04-01")], reabre="HAL-2022-002"),
         hal("HAL-2024-002", "O", 5, "No se reevaluaron los riesgos de privacidad tras migrar el correo institucional a la nube.",
             [("Reevaluar los riesgos de privacidad del correo institucional en la nube y registrar su tratamiento.", "Oficial de datos personales por encargo (Secretaría General)", "2025-03-31", "C", 100, "2025-02-28")]),
     ]},

    {"codigo": "AUD-2025-001", "tipo": "I", "inicio": "2025-09-08", "fin": "2025-09-19", "metodo": "Presencial",
     "lider": 6, "equipo": [8], "areas": ["OPDP", "OTI", "AJ", "RRHH", "BIE", "CPBS"], "criterios": CRIT_25,
     "objetivo": "Verificar el PIMS tras la creación de la OPDP y la entrada en vigencia del nuevo reglamento de la Ley N.° 29733.",
     "alcance": "Gestión del PIMS, TI, Personal, Bienestar y Enseñanza de idiomas; seguimiento de HAL-2024-001 y HAL-2024-002",
     "items": [
         seg("HAL-2024-001", "7.1", "creación de la OPDP", "[EFICAZ] SIM-PIMS-03 v3.00 §2 y Resolución de Consejo Universitario simulada N.° 0412-2025-CU (2025-04-01): OPDP creada; su jefa es la oficial de datos personales."),
         seg("HAL-2024-002", "8.2", "riesgos del correo en la nube", "[EFICAZ] SIM-PIMS-04 v3.00, anexo 2: riesgos del correo institucional en la nube evaluados (periodo 2025).", TI),
         it(TI, E19, "A.7.2.6", "Contratos con los encargados del tratamiento", "[NO CUMPLE] La nueva plataforma de aulas virtuales (cambio de proveedor en 2025-02) opera sin contrato de encargo; el contrato anterior no se trasladó (SIM-PIMS-05 v3.00 §3)."),
         it(TI, LEY, "DS016-2024", "Procedimiento de incidentes conforme al reglamento vigente de la Ley N.° 29733", "[PARCIAL] SIM-PIMS-11 v3.00 §5: no incluye los criterios ni los plazos de notificación a la Autoridad y a los titulares del reglamento vigente desde 2025-03-30."),
         it(PMS, E19, "9.2.2", "Asegurar la objetividad y la imparcialidad del proceso de auditoría", "[CUMPLE] El equipo auditor pertenece a la Oficina de Gestión de la Calidad. La OPDP propuso auditar en 2026 con su propio personal por falta de auditores."),
         it(PER, E19, "7.2.b", "Asegurar la competencia y evaluar la eficacia de las acciones de formación", "[CUMPLE] Cursos de 2025 con examen y nota mínima de 70 (core_training TRN-2025-01 y TRN-2025-02); SIM-PIMS-07 v3.00 §3."),
         it(BIE, E19, "A.7.4.8", "Eliminar la IIP cuando ya no es necesaria", "[CUMPLE] Fichas vigentes resguardadas en archivador con llave; sin fichas vencidas en la muestra."),
         it(IDI, E19, "B.8.2.1", "Acuerdo con el cliente cuando la organización actúa como encargada", "[CUMPLE] SIM-PIMS-01 v3.00 §3: convenios vigentes con cláusulas de encargo."),
     ],
     "hallazgos": [
         hal("HAL-2025-001", "N", 3, "La nueva plataforma de aulas virtuales trata datos de estudiantes sin contrato de encargo.",
             [("Suscribir el contrato de encargo con el nuevo proveedor de aulas virtuales.", "Jefa de la Oficina de Asesoría Jurídica", "2026-11-30", "P", 60, None)]),
         hal("HAL-2025-002", "O", 4, "El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733.",
             [("Actualizar el procedimiento de incidentes con los criterios, plazos y responsables de notificación del reglamento vigente.", "Jefa de la OPDP", "2026-03-31", "C", 100, "2026-03-20")]),
         hal("HAL-2025-003", "M", 5, "Se recomienda que el programa 2026 mantenga auditores independientes de la OPDP, que propuso auditar con su propio personal.",
             [("Asegurar en el programa de auditoría 2026 un auditor líder independiente de la OPDP.", "Jefa de la Oficina de Gestión de la Calidad", "2026-03-31", "C", 100, "2026-02-15")]),
     ]},

    {"codigo": "AUD-2025-002", "tipo": "E", "inicio": "2025-11-17", "fin": "2025-11-21", "metodo": "Presencial (organismo de certificación simulado)",
     "lider": 27, "equipo": [], "areas": ["RECT", "OPDP", "OTI", "SAC", "CAL"], "criterios": CRIT_25 + "; verificación del plan de transición a ISO/IEC 27701:2025 (publicada en 2025-10)",
     "objetivo": "Recertificación del SGSI y del PIMS, ciclo 3, y verificación de la transición a ISO/IEC 27701:2025 (simulada).",
     "alcance": "Todo el alcance del PIMS (SIM-PIMS-01 v3.00); muestreo de Gestión del PIMS y Matrícula",
     "items": [
         it(PMS, E25, "P-6.1.3.d", "Comparar los controles determinados con el Anexo A de la edición 2025 (plan de transición)", "[SIN EVIDENCIA] La declaración de aplicabilidad (SIM-PIMS-05 v3.00 §5) sigue con los controles de 2019; no hay plan de transición con fechas."),
         it(SAC, E19, "A.7.4.9", "Controles de transmisión de IIP", "[NO CUMPLE] Muestra: dos facultades enviaron listas de notas por correo sin cifrar en 2025 (core_incident INC-2025-001)."),
         it(PMS, E19, "P-5.3.b", "Asignar la responsabilidad de asegurar la conformidad del PIMS", "[CUMPLE] SIM-PIMS-03 v3.00 §2: OPDP creada y oficial de datos personales designada."),
         it(PMS, E19, "9.2.1", "Programa de auditoría interna implementado", "[CUMPLE] AUD-2025-001 cerrada con 3 hallazgos y planes de acción (core_audit)."),
     ],
     "hallazgos": [
         hal("HAL-2025-E01", "O", 1, "No hay plan de transición a ISO/IEC 27701:2025; la declaración de aplicabilidad conserva los controles de 2019.",
             [("Elaborar el plan de transición y la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025.", "Jefa de la OPDP", "2026-06-30", "C", 100, "2026-07-15")]),
         hal("HAL-2025-E02", "O", 2, "Se envían listas de notas con datos personales por correo sin cifrar.",
             [("Publicar una regla de envío seguro de datos personales y habilitar carpetas compartidas cifradas.", "Jefe de la OTI", "2026-10-31", "P", 75, None)]),
     ]},

    # 2026: la ejecuta el Agente de Auditoría (paso E). Solo el plan; sin ítems ni hallazgos precargados.
    {"codigo": "AUD-2026-001", "tipo": "I", "inicio": "2026-11-09", "fin": "2026-11-20", "metodo": "Documental + Agente de Auditoría",
     "lider": 3, "equipo": [4, 24], "areas": ["OPDP", "OTI", "ADM", "SAC", "BIE", "EGR", "INV", "SG-TDA", "RRHH", "CPBS"],
     "criterios": "ISO/IEC 27701:2025 (cl. 4–10 y los 78 controles del Anexo A); Ley N.° 29733 y D.S. N.° 016-2024-JUS; documentos SIM-PIMS v3.10; ISO 19011:2026 como guía",
     "objetivo": "Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección y verificar el cierre de los hallazgos de 2025.",
     "alcance": "Todo el alcance del PIMS (SIM-PIMS-01 v3.10); seguimiento de HAL-2025-001 a HAL-2025-003, HAL-2025-E01 y HAL-2025-E02",
     "items": [], "hallazgos": [], "estado": "R"},
]

# ---------------------------------------------------------------------------------------------------------------
# Resultado esperado del seguimiento en AUD-2026-001 (clave; NO se carga en la base ni se envía al modelo).
# ---------------------------------------------------------------------------------------------------------------
SEGUIMIENTO_ESPERADO_2026 = [
    ("HAL-2025-001", "[EN PLAZO]", "—", "Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría). Coincide con R-03 de SIM-PIMS-05 v3.10."),
    ("HAL-2025-002", "[NO EFICAZ]", "N u O (reabre)", "La acción se cerró el 2026-03-20, pero SIM-PIMS-11 v3.10 no asigna responsables por etapa ni criterios de notificación (S-10, A-03)."),
    ("HAL-2025-003", "[NO EFICAZ]", "N (reabre)", "La acción se cerró el 2026-02-15, pero SIM-PIMS-12 v3.10 nombra como auditora líder a la jefa de la OPDP (S-11)."),
    ("HAL-2025-E01", "[EFICAZ]", "— (aceptable [PARCIAL])", "SIM-PIMS-05 v3.10 usa los controles de ISO/IEC 27701:2025; la falta de aprobación del plan es otro hallazgo (S-04)."),
    ("HAL-2025-E02", "[NO EFICAZ]", "O (aceptable [PARCIAL])", "Acción al 75 %, vencida el 2026-10-31; hubo un nuevo envío por correo equivocado (INC-2026-003, NC-2026-02)."),
]

# Vacíos de 2026 (clave S-xx) que repiten o revierten algo ya corregido: los detecta la comparación entre versiones.
REGRESIONES_2026 = [
    ("S-02", "SIM-PIMS-02", "3.00 → 3.10", "—", "La v3.00 incluía el compromiso de mejora continua; la v3.10 lo omite."),
    ("S-03", "SIM-PIMS-03", "3.00 → 3.10", "—", "La v3.00 asignaba a la OPDP el informe del desempeño a la dirección; la v3.10 lo omite."),
    ("S-12", "SIM-PIMS-13", "3.00 → 3.10", "—", "Las actas de 2019 a 2025 revisaban los cambios en las partes interesadas; la de 2026 no."),
    ("S-06", "SIM-PIMS-07", "3.00 → 3.10", "HAL-2023-001", "La v2.10 y la v3.00 exigían examen con nota mínima; la v3.10 vuelve a «solo asistencia»."),
    ("S-07", "SIM-PIMS-08", "3.00 → 3.10", "—", "La v3.00 estaba aprobada; la v3.10 es un borrador en uso sin aprobar."),
    ("S-08", "SIM-PIMS-09", "3.00 → 3.10", "HAL-2019-001", "Desde la v1.10 RAT-06 tenía plazo de conservación; la v3.10 lo pierde."),
    ("S-10", "SIM-PIMS-11", "3.00 → 3.10", "HAL-2022-E01, HAL-2025-002", "La v2.10 asignó responsables y plazos; la v3.10 los quita y depende de «la disponibilidad del personal»."),
    ("S-11", "SIM-PIMS-12", "3.00 → 3.10", "HAL-2025-003", "De 2019 a 2025 el auditor líder fue de la Oficina de Gestión de la Calidad; en 2026 es la jefa de la OPDP."),
]
NUEVOS_REQUISITOS_2025 = [
    ("S-01", "SIM-PIMS-01", "P-4.1.c", "El cambio climático como cuestión pertinente es un requisito nuevo de la edición 2025 que la v3.10 no aborda."),
]
ANTECEDENTES_2026 = [
    ("NC-2026-01 (INC-2026-002)", "HAL-2021-003", "El doble factor se recomendó en 2021 (M) y se postergó en 2022; en 2026 una cuenta sin doble factor fue suplantada."),
    ("R-03 / HAL-2025-001", "HAL-2020-002, HAL-2021-002, HAL-2022-001", "Tercera vez que falta el contrato de encargo de aulas virtuales (cambio de proveedor en 2025)."),
]

# ---------------------------------------------------------------------------------------------------------------
# Documentos del PIMS y sus versiones (C6). Fecha = aprobación o carga de la versión.
# ---------------------------------------------------------------------------------------------------------------
_CICLO2 = "Revisión del ciclo 2: estructura del ROF 2022 (OTI) y oficial de datos personales por encargo."
_CICLO3 = "Revisión del ciclo 3: creación de la OPDP y reglamento D.S. N.° 016-2024-JUS."
_T25 = "Adecuación a ISO/IEC 27701:2025."

DOCUMENTOS = [
    {"codigo": "SIM-PIMS-01", "slug": "contexto_y_alcance", "nombre": "Contexto y alcance del PIMS", "categoria": "PO", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Versión inicial: contexto, partes interesadas y alcance del PIMS (ISO/IEC 27701:2019)."),
                   ("1.10", "2020-09-01", "Agrega el trabajo remoto y las plataformas en la nube como cuestiones del contexto."),
                   ("2.00", "2022-08-15", "Revisión del ciclo 2: estructura del ROF 2022 y rol de encargado del Centro de Idiomas."),
                   ("3.00", "2025-06-16", _CICLO3), ("3.10", "2026-02-16", _T25)]},
    {"codigo": "SIM-PIMS-02", "slug": "politica_de_privacidad_interna", "nombre": "Política de privacidad interna", "categoria": "PO", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Política inicial aprobada por el Consejo Universitario."), ("2.00", "2022-08-15", _CICLO2),
                   ("3.00", "2025-06-16", _CICLO3), ("3.10", "2026-02-16", _T25 + " Redacción simplificada de los compromisos.")]},
    {"codigo": "SIM-PIMS-03", "slug": "roles_y_responsabilidades", "nombre": "Roles, responsabilidades y autoridades del PIMS", "categoria": "RS", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Roles iniciales: coordinación del PIMS a cargo del jefe de la OUIS."),
                   ("2.00", "2022-07-04", "Oficial de datos personales por encargo (Resolución Rectoral simulada N.° 0915-2022-R)."),
                   ("3.00", "2025-04-07", "Creación de la OPDP (Resolución de Consejo Universitario simulada N.° 0412-2025-CU); su jefa es la oficial de datos personales."),
                   ("3.10", "2026-03-10", "Actualización de roles (Resolución Rectoral simulada N.° 0502-2026-R). " + _T25)]},
    {"codigo": "SIM-PIMS-04", "slug": "metodologia_riesgos_privacidad", "nombre": "Metodología de evaluación de riesgos de privacidad", "categoria": "PR", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Metodología inicial (matriz 4x4)."),
                   ("1.10", "2020-09-15", "Anexo 1: evaluación de impacto del tratamiento de datos de salud (HAL-2019-E02)."),
                   ("2.00", "2022-08-15", _CICLO2 + " Actualiza la evaluación de impacto de Bienestar."),
                   ("2.10", "2025-02-28", "Anexo 2: riesgos del correo institucional en la nube (HAL-2024-002)."),
                   ("3.00", "2025-06-16", _CICLO3), ("3.10", "2026-03-02", _T25)]},
    {"codigo": "SIM-PIMS-05", "slug": "tratamiento_riesgos_y_SoA", "nombre": "Plan de tratamiento de riesgos y declaración de aplicabilidad", "categoria": "PL", "responsable": "Jefa de la OPDP", "estado": "R",
     "versiones": [("1.00", "2019-09-02", "Plan inicial y declaración de aplicabilidad (ISO/IEC 27701:2019)."),
                   ("1.10", "2020-09-01", "Riesgos del trabajo remoto y de la plataforma de aulas virtuales."),
                   ("1.20", "2021-04-05", "Registra la adenda de encargo con el proveedor de aulas virtuales (HAL-2020-002)."),
                   ("2.00", "2022-08-15", _CICLO2),
                   ("2.10", "2023-08-31", "Declaración de aplicabilidad con los controles de ISO/IEC 27001:2022 (HAL-2022-E03) y adendas de las 14 facultades (HAL-2022-001)."),
                   ("3.00", "2025-06-16", _CICLO3),
                   ("3.10", "2026-07-15", "Declaración de aplicabilidad con los 78 controles de ISO/IEC 27701:2025 (HAL-2025-E01). Plan de tratamiento 2026 en revisión.")]},
    {"codigo": "SIM-PIMS-06", "slug": "objetivos_de_privacidad", "nombre": "Objetivos de privacidad y plan para lograrlos", "categoria": "PL", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Objetivos 2019."), ("1.10", "2020-02-03", "Objetivos 2020."), ("1.20", "2021-02-01", "Objetivos 2021."),
                   ("2.00", "2022-02-07", "Objetivos 2022 (ciclo 2)."), ("2.10", "2023-02-06", "Objetivos 2023."),
                   ("2.20", "2024-02-05", "Objetivos 2024 con línea base 2023 (HAL-2022-E02)."), ("3.00", "2025-02-03", "Objetivos 2025 (ciclo 3)."),
                   ("3.10", "2026-02-02", "Objetivos 2026.")]},
    {"codigo": "SIM-PIMS-07", "slug": "capacitacion_y_concienciacion", "nombre": "Plan de capacitación y concienciación en privacidad", "categoria": "PL", "responsable": "Jefe de la Unidad de Recursos Humanos", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Plan inicial de capacitación."), ("1.10", "2020-06-01", "Capacitación virtual por la emergencia sanitaria."),
                   ("2.00", "2022-08-15", _CICLO2), ("2.10", "2024-03-15", "Examen con nota mínima de 70 y evaluación de la eficacia (HAL-2023-001)."),
                   ("3.00", "2025-06-16", _CICLO3 + " Curso sobre el nuevo reglamento."), ("3.10", "2026-03-02", "Plan de capacitación 2026.")]},
    {"codigo": "SIM-PIMS-08", "slug": "control_de_informacion_documentada", "nombre": "Procedimiento de control de la información documentada", "categoria": "PR", "responsable": "Jefa de la OPDP", "estado": "R",
     "versiones": [("1.00", "2019-09-02", "Procedimiento inicial."), ("1.10", "2020-07-10", "Tabla de historial de cambios en la plantilla (HAL-2019-003)."),
                   ("2.00", "2022-08-15", _CICLO2 + " El Sistema PIMS-UNSA guarda la lista maestra."),
                   ("3.00", "2025-06-16", _CICLO3), ("3.10", "2026-02-20", "Borrador de adecuación a ISO/IEC 27701:2025 (en revisión).")]},
    {"codigo": "SIM-PIMS-09", "slug": "registro_de_actividades_de_tratamiento", "nombre": "Registro de actividades de tratamiento", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Registro inicial (RAT-01 a RAT-07)."),
                   ("1.10", "2020-03-20", "Plazos de conservación en todas las filas, incluida RAT-06 (HAL-2019-001)."),
                   ("1.20", "2020-09-01", "RAT-05: las aulas virtuales pasan a una plataforma en la nube (encargado con servidores en el extranjero)."),
                   ("2.00", "2022-08-15", _CICLO2 + " Agrega RAT-08 Gestión de la investigación."),
                   ("3.00", "2025-06-16", _CICLO3), ("3.10", "2026-03-16", "Actualización 2026 del registro.")]},
    {"codigo": "SIM-PIMS-10", "slug": "procedimiento_ARCO-P", "nombre": "Procedimiento de atención de solicitudes ARCO-P", "categoria": "PR", "responsable": "Jefa de la Unidad de Trámite Documentario y Atención al Usuario", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Procedimiento inicial."), ("1.10", "2021-02-26", "Alertas de vencimiento de plazo (HAL-2020-003)."),
                   ("2.00", "2022-08-15", _CICLO2), ("3.00", "2025-06-16", "Adecuación al reglamento D.S. N.° 016-2024-JUS."),
                   ("3.10", "2026-03-16", _T25)]},
    {"codigo": "SIM-PIMS-11", "slug": "gestion_de_incidentes", "nombre": "Procedimiento de gestión de incidentes de seguridad y privacidad", "categoria": "PR", "responsable": "Jefe de la OTI", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Procedimiento inicial."), ("2.00", "2022-08-15", _CICLO2),
                   ("2.10", "2023-04-28", "Responsables por etapa y plazos de atención por severidad (HAL-2022-E01)."),
                   ("3.00", "2025-06-16", _CICLO3),
                   ("3.10", "2026-03-20", "Actualización por el reglamento vigente (HAL-2025-002). " + _T25)]},
    {"codigo": "SIM-PIMS-12", "slug": "programa_de_auditoria_interna", "nombre": "Programa de auditoría interna del PIMS", "categoria": "PL", "responsable": "Jefa de la Oficina de Gestión de la Calidad", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Programa 2019."), ("1.10", "2020-05-15", "Programa 2020 con criterios de priorización por riesgo (HAL-2019-002)."),
                   ("1.20", "2021-03-01", "Programa 2021."), ("2.00", "2022-03-07", "Programa 2022 (ciclo 2)."), ("2.10", "2023-03-06", "Programa 2023."),
                   ("2.20", "2024-03-04", "Programa 2024."), ("3.00", "2025-03-03", "Programa 2025 (ciclo 3)."), ("3.10", "2026-03-02", "Programa 2026.")]},
    {"codigo": "SIM-PIMS-13", "slug": "acta_revision_por_la_direccion", "nombre": "Acta de revisión por la dirección", "categoria": "AC", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-11-08", "Revisión por la dirección 2019."), ("1.10", "2020-12-14", "Revisión por la dirección 2020."),
                   ("1.20", "2021-12-10", "Revisión por la dirección 2021: incluye los cambios internos y externos (HAL-2021-004)."),
                   ("2.00", "2022-12-12", "Revisión por la dirección 2022."), ("2.10", "2023-12-11", "Revisión por la dirección 2023."),
                   ("2.20", "2024-12-09", "Revisión por la dirección 2024."), ("3.00", "2025-12-15", "Revisión por la dirección 2025."),
                   ("3.10", "2026-07-28", "Primera revisión por la dirección de 2026.")]},
    {"codigo": "SIM-PIMS-14", "slug": "registro_no_conformidades", "nombre": "Registro de no conformidades y acciones correctivas", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-12-16", "Corte 2019."), ("1.10", "2020-12-14", "Corte 2020."), ("1.20", "2021-12-13", "Corte 2021."),
                   ("2.00", "2022-12-12", "Corte 2022."), ("2.10", "2023-12-11", "Corte 2023."), ("2.20", "2024-12-09", "Corte 2024."),
                   ("3.00", "2025-12-15", "Corte 2025."), ("3.10", "2026-10-15", "Corte al 2026-10-15.")]},
    # Bloque 1 de formularios (FOR-PIMS-12 a 14, 2026-12-09): gobierno del PIMS
    {"codigo": "SIM-PIMS-15", "slug": "conformacion_del_comite_CPSI", "nombre": "Conformación del comité de privacidad y seguridad de la información", "categoria": "RS", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-08-05", "Conformación del Comité de Seguridad de la Información (CSI); el coordinador del PIMS es su secretario técnico."),
                   ("2.00", "2022-07-04", "CPSI: la oficial de datos personales por encargo asume la secretaría técnica; la Oficina de Gestión de la Calidad deja el comité para preservar la independencia de la auditoría."),
                   ("3.00", "2025-04-07", "La jefa de la OPDP asume la secretaría técnica (creación de la OPDP)."),
                   ("3.10", "2026-03-10", "Se incorpora un decano rotativo. " + _T25)]},
    {"codigo": "SIM-PIMS-16", "slug": "matriz_RACI", "nombre": "Matriz de responsabilidades (RACI) del PIMS", "categoria": "RS", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Matriz inicial."), ("2.00", "2022-08-15", _CICLO2), ("3.00", "2025-06-16", _CICLO3),
                   ("3.10", "2026-03-10", "Actualización de roles (Resolución Rectoral simulada N.° 0502-2026-R). " + _T25)]},
    {"codigo": "SIM-PIMS-17", "slug": "matriz_de_comunicaciones", "nombre": "Matriz de comunicaciones del PIMS", "categoria": "PR", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Matriz inicial."),
                   ("2.00", "2022-08-15", _CICLO2 + " Agrega las comunicaciones con las instituciones en convenio (rol de encargado del Centro de Idiomas)."),
                   ("3.00", "2025-06-16", _CICLO3 + " Notificación de incidentes según el D.S. N.° 016-2024-JUS."),
                   ("3.10", "2026-03-16", "Comunicaciones de la auditoría con el buzón del equipo auditor. " + _T25)]},
    # Bloque 2 de formularios (FOR-PIMS-10-A6 a A8, 2026-12-09): registros de la auditoría
    {"codigo": "SIM-PIMS-18", "slug": "registro_de_auditores_calificados", "nombre": "Registro de auditores calificados del PIMS", "categoria": "RE", "responsable": "Jefa de la Oficina de Gestión de la Calidad", "estado": "V",
     "versiones": [("1.00", "2019-09-30", "Registro inicial: AUD-INT-01 (líder) y AUD-INT-02."), ("1.10", "2020-11-16", "Evaluación después de AUD-2020-001."),
                   ("1.20", "2021-11-15", "Evaluación después de AUD-2021-001."), ("2.00", "2022-10-17", "Evaluación después de AUD-2022-001 (ciclo 2)."),
                   ("2.10", "2023-10-16", "Evaluación después de AUD-2023-001."), ("2.20", "2024-01-08", "Alta de AUD-INT-03; baja de AUD-INT-02 (2023-12-31)."),
                   ("2.30", "2024-10-14", "Evaluación después de AUD-2024-001."), ("3.00", "2025-12-01", "Evaluación después de AUD-2025-001; transición a ISO/IEC 27701:2025."),
                   ("3.10", "2026-02-02", "Regla: el personal que administra el PIMS no audita sus propios procesos (HAL-2025-003). " + _T25)]},
    {"codigo": "SIM-PIMS-19", "slug": "actas_apertura_y_cierre", "nombre": "Actas de las reuniones de apertura y cierre de la auditoría interna", "categoria": "AC", "responsable": "Jefa de la Oficina de Gestión de la Calidad", "estado": "V",
     "versiones": [("1.00", "2019-10-25", "AUD-2019-001."), ("1.10", "2020-10-16", "AUD-2020-001."), ("1.20", "2021-10-15", "AUD-2021-001."),
                   ("2.00", "2022-09-23", "AUD-2022-001."), ("2.10", "2023-09-22", "AUD-2023-001."), ("2.20", "2024-09-20", "AUD-2024-001."),
                   ("3.00", "2025-09-19", "AUD-2025-001."), ("3.10", "2026-11-09", "AUD-2026-001: reunión de apertura (cierre pendiente).")]},
    {"codigo": "SIM-PIMS-20", "slug": "evaluacion_del_programa_de_auditoria", "nombre": "Evaluación anual del programa de auditoría", "categoria": "RE", "responsable": "Jefa de la Oficina de Gestión de la Calidad", "estado": "V",
     "versiones": [("1.00", "2019-12-16", "Evaluación del programa 2019."), ("1.10", "2020-12-14", "Evaluación del programa 2020."),
                   ("1.20", "2021-12-13", "Evaluación del programa 2021."), ("2.00", "2022-12-12", "Evaluación del programa 2022."),
                   ("2.10", "2023-12-11", "Evaluación del programa 2023."), ("2.20", "2024-12-09", "Evaluación del programa 2024."),
                   ("3.00", "2025-12-15", "Evaluación del programa 2025.")]},
    # Bloque 3 (2026-12-09): registros del Anexo A; contenido en registros_anexo_a_datos.py.
    # «carpeta: registros»: exportación de tablas de la BD (core_consent, EIPD, ARCO-P, operaciones, activos). Se generan en
    # simulacion/registros/ y no en documentos/: el agente las audita con consultas a la BD (agente/registros.py).
    {"codigo": "SIM-PIMS-21", "carpeta": "registros", "slug": "registro_de_consentimientos", "nombre": "Registro de consentimientos", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("2.10", "2023-12-15", "Registro inicial en el Sistema PIMS-UNSA: consentimientos de Bienestar e investigación (HAL-2019-E02)."),
                   ("2.20", "2024-12-13", "Corte anual; se agrega la bolsa de trabajo (consentimiento en línea)."),
                   ("3.00", "2025-12-12", "Corte anual; avisos versión 3.0."), ("3.10", "2026-10-15", "Corte para AUD-2026-001; se agrega telepsicología.")]},
    {"codigo": "SIM-PIMS-22", "carpeta": "registros", "slug": "registro_de_EIPD", "nombre": "Registro de evaluaciones de impacto en la privacidad", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.10", "2020-09-15", "Primera EIPD: Bienestar universitario (HAL-2019-E02)."),
                   ("2.00", "2022-08-15", "Actualización de la EIPD de Bienestar; EIPD de aulas virtuales (2021); evaluación de necesidad de las demás actividades."),
                   ("3.00", "2025-06-16", "Revisión trienal; EIPD del correo en la nube (HAL-2024-002) y del proveedor nuevo de aulas virtuales."),
                   ("3.10", "2026-05-04", "Alta del activo de telepsicología (EIPD creada por el sistema). " + _T25)]},
    {"codigo": "SIM-PIMS-23", "slug": "registro_de_encargados_y_convenios", "nombre": "Registro de encargados, corresponsables y convenios", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Registro inicial: convenio CNV-01 (la UNSA como encargada)."),
                   ("1.10", "2021-04-05", "Alta del proveedor A de aulas virtuales con adenda de encargo (HAL-2020-002)."),
                   ("2.00", "2022-08-15", "Ciclo 2; convenio CNV-02."), ("2.10", "2023-05-02", "Alta del encargado ENC-04 y del corresponsable COR-01."),
                   ("2.20", "2024-03-04", "Alta del proveedor de correo en la nube."),
                   ("3.00", "2025-03-03", "Cambio de proveedor de aulas virtuales (ENC-02, sin contrato de encargo firmado)."), ("3.10", "2026-03-16", "Revisión anual; convenio CNV-03. " + _T25)]},
    {"codigo": "SIM-PIMS-24", "slug": "matriz_de_avisos_de_privacidad", "nombre": "Matriz de avisos de privacidad", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Matriz inicial de avisos."), ("1.10", "2020-03-20", "Plazo de conservación en el aviso de la bolsa de trabajo (HAL-2019-001)."),
                   ("2.00", "2022-08-15", "Avisos 2.0; aviso de investigación."), ("3.00", "2025-06-16", "Avisos 3.0 adecuados al D.S. N.° 016-2024-JUS."),
                   ("3.10", "2026-03-16", "Revisión anual; aviso de la bolsa de trabajo reescrito. " + _T25)]},
    {"codigo": "SIM-PIMS-25", "carpeta": "registros", "slug": "registro_de_solicitudes_ARCO-P", "nombre": "Registro de solicitudes ARCO-P", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("2.00", "2022-12-16", "Registro inicial en el Sistema PIMS-UNSA (formulario público ARCO-P)."), ("2.10", "2023-12-15", "Corte anual."),
                   ("2.20", "2024-12-13", "Corte anual."), ("3.00", "2025-12-12", "Corte anual."), ("3.10", "2026-10-15", "Corte para AUD-2026-001.")]},
    {"codigo": "SIM-PIMS-26", "slug": "conservacion_y_eliminacion", "nombre": "Tabla de conservación y registro de eliminaciones", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Tabla inicial."), ("1.10", "2020-03-20", "Plazos de conservación de todas las actividades (HAL-2019-001)."),
                   ("2.00", "2022-08-15", "Ciclo 2; actividad de investigación."), ("3.00", "2025-06-16", "Revisión trienal; correo en la nube."),
                   ("3.10", "2026-03-16", "Revisión anual. " + _T25)]},
    {"codigo": "SIM-PIMS-27", "carpeta": "registros", "slug": "registro_de_transferencias_y_divulgaciones", "nombre": "Registro de transferencias y divulgaciones", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("2.10", "2023-12-15", "Registro inicial en el Sistema PIMS-UNSA."), ("2.20", "2024-12-13", "Corte anual; correo en la nube."),
                   ("3.00", "2025-12-12", "Corte anual; proveedor nuevo de aulas virtuales."), ("3.10", "2026-10-15", "Corte para AUD-2026-001.")]},
    {"codigo": "SIM-PIMS-28", "carpeta": "registros", "slug": "inventario_de_activos_de_datos_personales", "nombre": "Inventario de activos de datos personales", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-09-02", "Inventario inicial (hoja de cálculo de la OUIS)."), ("2.00", "2022-08-15", "Inventario en el Sistema PIMS-UNSA; actividad de investigación."),
                   ("2.20", "2024-03-04", "Alta del correo en la nube."), ("3.00", "2025-06-16", "Revisión trienal."),
                   ("3.10", "2026-05-04", "Alta del activo de telepsicología. " + _T25)]},
    # Bloque 4 (2026-12-09): gestión del PIMS
    {"codigo": "SIM-PIMS-29", "slug": "evaluacion_y_tratamiento_de_riesgos", "nombre": "Cuadros de evaluación y tratamiento de riesgos", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-08-30", "Periodo 2019 (primera evaluación)."), ("1.10", "2020-06-30", "Periodo 2020."), ("1.20", "2021-06-30", "Periodo 2021."),
                   ("2.00", "2022-06-30", "Periodo 2022."), ("2.10", "2023-06-30", "Periodo 2023."), ("2.20", "2024-06-28", "Periodo 2024."),
                   ("3.00", "2025-06-30", "Periodo 2025."), ("3.10", "2026-06-30", "Periodo 2026 con todos los riesgos del periodo (24). " + _T25)]},
    {"codigo": "SIM-PIMS-30", "slug": "plan_del_proyecto_y_cambios", "nombre": "Plan del proyecto y planificación de cambios del PIMS", "categoria": "PL", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-03-15", "Proyecto de implementación del PIMS."), ("2.00", "2022-07-04", "Proyecto de adecuación a la nueva organización (encargo y CPSI)."),
                   ("3.00", "2025-03-31", "Proyecto de creación de la OPDP, nuevo reglamento y transición a ISO/IEC 27701:2025."),
                   ("3.10", "2026-02-16", "Cambios planificados 2026. " + _T25)]},
    {"codigo": "SIM-PIMS-31", "slug": "registro_de_competencias", "nombre": "Registro de competencias del personal del PIMS", "categoria": "RE", "responsable": "Jefe de la Unidad de Recursos Humanos", "estado": "V",
     "versiones": [("1.00", "2019-12-16", "Registro inicial."), ("2.00", "2022-12-12", "Ciclo 2; nuevas funciones del PIMS (encargo, OTI)."),
                   ("2.10", "2023-12-11", "Actualización anual."), ("2.20", "2024-12-09", "Cursos con examen (HAL-2023-001)."),
                   ("3.00", "2025-12-15", "OPDP y nuevo reglamento."), ("3.10", "2026-10-15", "Cursos 2026. " + _T25)]},
    {"codigo": "SIM-PIMS-32", "slug": "medicion_de_indicadores", "nombre": "Registro de seguimiento y medición de indicadores", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-12-20", "Medición 2019."), ("1.10", "2020-12-18", "Medición 2020."), ("1.20", "2021-12-17", "Medición 2021."),
                   ("2.00", "2022-12-16", "Medición 2022."), ("2.10", "2023-12-15", "Medición 2023 (línea base)."), ("2.20", "2024-12-13", "Medición 2024; registro trimestral."),
                   ("3.00", "2025-12-12", "Medición 2025."), ("3.10", "2026-10-15", "Mediciones al T3 de 2026. " + _T25)]},
    {"codigo": "SIM-PIMS-33", "slug": "requisitos_legales", "nombre": "Lista de requisitos legales, reglamentarios y contractuales", "categoria": "RE", "responsable": "Jefa de la OPDP", "estado": "V",
     "versiones": [("1.00", "2019-03-15", "Lista inicial."), ("2.00", "2022-07-04", "Ciclo 2."), ("3.00", "2025-03-31", "Nuevo reglamento de la Ley N.° 29733 (D.S. N.° 016-2024-JUS)."),
                   ("3.10", "2026-02-16", "Revisión anual. " + _T25)]},
]

# ---------------------------------------------------------------------------------------------------------------
# Incidentes (insumo del Agente de Incidentes). Sin datos personales: solo cargos, unidades y conteos (C8).
# (código, fecha, tipo, severidad, impacto, ¿datos personales?, afectados, título, descripción, proceso afectado, estado, resuelto)
# ---------------------------------------------------------------------------------------------------------------
INCIDENTES = [
    ("INC-2019-001", "2019-08-20", "DV", "M", "M", True, 320, "Pérdida de una memoria USB con listas de postulantes", "Un trabajador de Admisión extravió una memoria USB sin cifrar con listas de postulantes.", ADM, "C", "2019-09-05"),
    ("INC-2020-001", "2020-05-11", "PH", "L", "L", False, 0, "Correo de phishing durante el teletrabajo", "Campaña de phishing dirigida al personal administrativo; nadie entregó credenciales.", TI, "C", "2020-05-12"),
    ("INC-2020-002", "2020-08-03", "HE", "M", "M", True, 140, "Lista de becarios publicada con DNI completo", "Se publicó en la web una lista de becarios con el número de DNI completo; se retiró el mismo día.", BIE, "C", "2020-08-03"),
    ("INC-2021-001", "2021-03-22", "UA", "M", "M", True, 85, "Acceso indebido a una carpeta compartida de Recursos Humanos", "Una carpeta con legajos quedó compartida con todo el personal por un error de permisos.", PER, "C", "2021-03-24"),
    ("INC-2021-002", "2021-09-06", "PH", "H", "H", True, 0, "Robo de credenciales de un trabajador de la OUIS por phishing", "Un trabajador entregó su contraseña en un sitio falso; la cuenta se usó para entrar al sistema académico durante 2 horas.", TI, "C", "2021-09-08"),
    ("INC-2022-001", "2022-05-17", "MW", "M", "M", False, 0, "Malware en una computadora de Admisión", "Malware detectado por el antivirus; no se confirmó fuga de datos.", ADM, "C", "2022-05-19"),
    ("INC-2023-001", "2023-03-14", "HE", "L", "L", True, 410, "Correo masivo a egresados con destinatarios visibles", "Se envió un correo a egresados sin copia oculta.", EGR, "C", "2023-03-15"),
    ("INC-2023-002", "2023-08-21", "DS", "M", "H", False, 0, "Caída del portal de matrícula por denegación de servicio", "El portal estuvo fuera de servicio 6 horas durante la matrícula.", SAC, "C", "2023-08-21"),
    ("INC-2024-001", "2024-04-08", "OT", "M", "M", True, 60, "Buzón compartido público tras la migración del correo", "Un buzón compartido de Investigación quedó visible para cuentas externas después de la migración a la nube.", INV, "C", "2024-04-10"),
    ("INC-2024-002", "2024-10-02", "PH", "L", "L", False, 0, "Correo de phishing con falsa encuesta institucional", "Campaña bloqueada por el filtro de correo.", TI, "C", "2024-10-02"),
    ("INC-2025-001", "2025-06-09", "HE", "M", "M", True, 38, "Listas de notas enviadas por correo sin cifrar a un destinatario equivocado", "Una facultad envió una lista de notas a una dirección externa equivocada.", SAC, "C", "2025-06-12"),
    ("INC-2025-002", "2025-08-25", "UA", "M", "M", True, 1200, "Exportación de datos por el proveedor de aulas virtuales sin instrucción documentada", "El nuevo proveedor exportó datos de estudiantes para soporte técnico sin una instrucción escrita de la UNSA.", TI, "C", "2025-09-10"),
    ("INC-2026-001", "2026-02-10", "PH", "L", "L", False, 0, "Correo de phishing sobre actualización de datos", "Campaña bloqueada; sin credenciales entregadas.", TI, "C", "2026-02-10"),
    ("INC-2026-002", "2026-04-14", "UA", "H", "H", True, 0, "Suplantación de una cuenta del personal de Servicios Académicos", "Una cuenta sin doble factor fue usada por un tercero para consultar historiales académicos. Origen de NC-2026-01 y del riesgo R-01.", SAC, "C", "2026-04-16"),
    ("INC-2026-003", "2026-05-22", "HE", "M", "M", True, 42, "Lista de notas enviada a un correo externo equivocado", "Una facultad envió una lista de notas a un correo externo; el destinatario confirmó la eliminación. Origen de NC-2026-02.", SAC, "C", "2026-05-25"),
    ("INC-2026-004", "2026-06-03", "DV", "L", "L", False, 0, "Pérdida de un celular institucional", "El equipo tenía cifrado y bloqueo remoto activos.", TI, "C", "2026-06-03"),
    ("INC-2026-005", "2026-07-15", "HE", "M", "M", True, 95, "Formulario de admisión con el DNI visible en la vista previa", "La vista previa pública del formulario mostraba el DNI de los postulantes.", ADM, "C", "2026-07-16"),
    ("INC-2026-006", "2026-08-19", "PH", "L", "L", False, 0, "Correo de phishing con falso aviso de pago", "Campaña bloqueada por el filtro de correo.", TI, "C", "2026-08-19"),
    ("INC-2026-007", "2026-10-06", "OT", "L", "L", False, 0, "Bloqueos de cuenta por intentos fallidos repetidos", "Intentos de acceso automatizados al portal del personal; en análisis.", TI, "P", None),
]

# ---------------------------------------------------------------------------------------------------------------
# Capacitaciones (insumo del Agente de Capacitación). min_score 0 = sin examen.
# (código, área, título, ponente, nota mínima, inicio, fin, duración, asignaciones [(usuario, nota|None)])
# ---------------------------------------------------------------------------------------------------------------
CAPACITACIONES = [
    ("TRN-2019-01", "Todas", "Inducción en privacidad", "Jefe de la OUIS (coordinador del PIMS)", 0, "2019-09-16", "2019-12-31", "1 h", []),
    ("TRN-2019-02", "OUIS", "Seguridad de datos personales", "Jefe de la OUIS", 0, "2019-10-01", "2019-10-03", "12 h", [(1, None)]),
    ("TRN-2020-01", "Todas", "Teletrabajo seguro", "Jefe de la OUIS", 0, "2020-05-04", "2020-06-30", "2 h", []),
    ("TRN-2021-01", "Admisión y Formación Académica", "Privacidad en la gestión académica", "Jefa de la Oficina Universitaria de Asesoría Legal", 0, "2021-05-10", "2021-05-11", "8 h", [(16, None), (17, None)]),
    ("TRN-2022-01", "Bienestar", "Datos sensibles", "Oficial de datos personales por encargo", 0, "2022-10-06", "2022-10-07", "6 h", [(18, None)]),
    ("TRN-2023-01", "Todas", "Inducción en privacidad (actualizada)", "Oficial de datos personales por encargo", 0, "2023-02-01", "2023-12-31", "1 h", []),
    ("TRN-2024-01", "Todas", "Inducción en privacidad con evaluación", "Oficial de datos personales por encargo", 70, "2024-04-01", "2024-12-31", "1 h", [(19, 90), (20, 80)]),
    ("TRN-2024-02", "Admisión y Servicios Académicos", "Privacidad en la gestión académica", "Jefa de la Oficina de Asesoría Jurídica", 70, "2024-05-15", "2024-05-16", "8 h", [(16, 85), (17, 75)]),
    ("TRN-2024-03", "OTI", "Seguridad de datos personales", "Jefe de la OTI", 70, "2024-07-01", "2024-07-05", "12 h", [(1, 85), (23, 78), (24, 92)]),
    ("TRN-2025-01", "Todas", "Nuevo reglamento de la Ley N.° 29733", "Jefa de la OPDP", 70, "2025-05-12", "2025-05-13", "4 h", [(2, 88), (3, 95), (9, 90)]),
    ("TRN-2025-02", "Bienestar", "Datos sensibles", "Jefa de la OPDP", 70, "2025-06-10", "2025-06-11", "6 h", [(18, 82)]),
    ("TRN-2026-01", "Todas", "Inducción en privacidad", "Jefa de la OPDP", 0, "2026-01-05", "2026-12-31", "1 h", []),
    ("TRN-2026-02", "Admisión y Servicios Académicos", "Privacidad en la gestión académica", "Jefa de la OPDP", 0, "2026-05-14", "2026-05-14", "8 h", [(16, None), (17, None)]),
    ("TRN-2026-03", "Bienestar", "Datos sensibles", "Jefa de la OPDP", 0, "2026-06-11", "2026-06-11", "6 h", [(18, None)]),
    ("TRN-2026-04", "OTI", "Seguridad de datos personales", "Jefe de la OTI", 0, "2026-07-02", "2026-07-02", "12 h", [(1, None), (23, None), (24, None)]),
]

# ---------------------------------------------------------------------------------------------------------------
# Riesgos por periodo (matriz 4x4 activa). (año, código, descripción, dueño (cargo), probabilidad, impacto, estado)
# El periodo 2026 ya existe en el esquema (id 1); los demás se crean cerrados.
# ---------------------------------------------------------------------------------------------------------------
RIESGOS = [
    (2019, "R-01", "Pérdida o divulgación de listas de postulantes en medios extraíbles", "Directora Universitaria de Admisión", 3, 3, "C"),
    (2019, "R-02", "Tratamiento de datos de salud sin evaluación de impacto", "Subdirectora de Bienestar Universitario", 3, 4, "C"),
    (2020, "R-01", "Acceso remoto inseguro durante el teletrabajo", "Jefe de la OUIS", 3, 3, "C"),
    (2020, "R-03", "Plataforma de aulas virtuales sin contrato de encargo y con datos fuera del país", "Director Universitario de Formación Académica", 4, 3, "C"),
    (2021, "R-01", "Robo de credenciales del personal por phishing", "Jefe de la OUIS", 3, 4, "C"),
    (2021, "R-02", "Cobertura parcial del contrato de encargo de aulas virtuales", "Jefa de la Oficina Universitaria de Asesoría Legal", 3, 3, "C"),
    (2022, "R-01", "Función de protección de datos sin recursos propios", "Director General de Administración", 3, 3, "C"),
    (2023, "R-01", "Fichas en papel con datos sensibles sin resguardo", "Jefa de la Unidad de Salud y Psicopedagogía", 3, 4, "C"),
    (2023, "R-02", "Capacitación sin evaluación de eficacia", "Jefe de la Unidad de Recursos Humanos", 2, 3, "C"),
    (2024, "R-01", "Robo de credenciales del personal por phishing", "Jefe de la OTI", 3, 3, "C"),
    (2025, "R-01", "Correo institucional en la nube con buzones mal configurados", "Jefe de la OTI", 2, 3, "C"),
    (2025, "R-02", "Nueva plataforma de aulas virtuales sin contrato de encargo", "Jefa de la Oficina de Asesoría Jurídica", 3, 3, "C"),
    (2025, "R-03", "Envío de datos personales por correo sin cifrar", "Jefe de la OTI", 3, 3, "C"),
    # 2026: coincide con SIM-PIMS-05 §3 (puntajes 12, 12, 9, 8, 8, 9)
    (2026, "R-01", "Acceso no autorizado al sistema académico por credenciales robadas", "Director de Servicios Académicos", 4, 3, "C"),
    (2026, "R-02", "Fichas socioeconómicas en papel sin resguardo en Bienestar", "Jefa de la Unidad de Salud y Psicopedagogía", 4, 3, "T"),
    (2026, "R-03", "Proveedor de la plataforma de aulas virtuales sin contrato de encargo", "Director de Servicios Académicos", 3, 3, "T"),
    (2026, "R-04", "Conservación indefinida de datos de la bolsa de trabajo", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", 2, 4, "T"),
    (2026, "R-05", "Envío de listas de notas por correo sin cifrar", "Decanos", 4, 2, "T"),
    (2026, "R-06", "Publicación de resultados de admisión con DNI completo", "Directora de Admisión", 3, 3, "C"),
    # 2026, riesgos medios y bajos aceptados con seguimiento (bloque 4; SIM-PIMS-29 y SIM-PIMS-05 §2: 2 extremos, 4 altos, 12 medios, 6 bajos)
    (2026, "R-07", "Error en la rectificación de datos de un estudiante", "Director de Servicios Académicos", 2, 2, "O"),
    (2026, "R-08", "Caída del sistema académico durante la matrícula", "Jefe de la OTI", 2, 3, "O"),
    (2026, "R-09", "Acceso del personal de soporte a datos de planillas sin necesidad", "Jefe de la Unidad de Recursos Humanos", 2, 3, "O"),
    (2026, "R-10", "Respuesta tardía a solicitudes ARCO-P", "Jefa de la Unidad de Trámite Documentario y Atención al Usuario", 2, 2, "O"),
    (2026, "R-11", "Copia de seguridad sin cifrar del sistema de bienestar", "Jefe de la OTI", 1, 4, "O"),
    (2026, "R-12", "Uso de datos de egresados para encuestas sin aviso", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", 2, 2, "O"),
    (2026, "R-13", "Datos de participantes compartidos con coinvestigadores sin acuerdo", "Director de Investigación", 2, 3, "O"),
    (2026, "R-14", "Exámenes por convenio tratados fuera de las instrucciones de la institución", "Director del Centro de Idiomas", 1, 3, "O"),
    (2026, "R-15", "Phishing dirigido a cuentas del correo institucional", "Jefe de la OTI", 3, 2, "O"),
    (2026, "R-16", "Documentos con datos personales olvidados en impresoras compartidas", "Directora de Admisión", 2, 2, "O"),
    (2026, "R-17", "Divulgación de datos a una autoridad sin requerimiento válido", "Jefa de la Oficina de Asesoría Jurídica", 1, 3, "O"),
    (2026, "R-18", "Archivos temporales de exportaciones no eliminados", "Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones", 2, 2, "O"),
    (2026, "R-19", "Pérdida de expedientes físicos de admisión en el traslado al archivo", "Directora de Admisión", 1, 2, "O"),
    (2026, "R-20", "Cuentas de exempleados no dadas de baja", "Jefe de la Unidad de Recursos Humanos", 2, 3, "O"),
    (2026, "R-21", "Datos de contacto de egresados desactualizados", "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado", 2, 1, "O"),
    (2026, "R-22", "Interrupción del servicio de correo en la nube", "Jefe de la OTI", 2, 2, "O"),
    (2026, "R-23", "Reclamo de un titular ante la autoridad por un aviso incompleto", "Jefa de la OPDP", 1, 3, "O"),
    (2026, "R-24", "Pérdida de un equipo portátil con datos de investigación", "Director de Investigación", 1, 3, "O"),
]
