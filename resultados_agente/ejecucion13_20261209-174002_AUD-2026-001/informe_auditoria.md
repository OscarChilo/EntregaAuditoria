# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 171 observaciones (ver `verificacion.md`).

| | |
|---|---|
| Auditoría | AUD-2026-001 — Auditoría interna del PIMS 2026 |
| Tipo | Interna |
| Fechas | 2026-11-09 a 2026-11-20 |
| Auditor líder | Ing. Rosa Ficticia Mamani, Jefa de la OPDP (según SIM-PIMS-12 v3.1) |
| Equipo auditor | Analista de la OPDP y un especialista de la OTI, con apoyo del agente de evidencias y auditoría |
| Destinatarios | Comité de Privacidad y Seguridad de la Información y dueños de proceso |

## 1. Objetivo, alcance y criterios

- **Objetivo:** Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección
- **Alcance:** Procesos del alcance del PIMS (SIM-PIMS-01 v3.1): admisión, matrícula y registro académico, bienestar universitario, gestión de personal, gestión de la investigación, bolsa de trabajo y seguimiento de egresados, y exámenes del Centro de Idiomas para instituciones en convenio (rol de encargado); revisión documental y pruebas sobre los registros de la BD-PIMS-UNSA (corte 2026-10-15)
- **Criterios:** Cláusulas 4 a 10 y controles del Anexo A de ISO/IEC 27701:2025 (los 78 controles); política SIM-PIMS-02

## 2. Metodología

Revisión documental de las evidencias entregadas, con apoyo del agente de IA (skills SK-02 a SK-04, modelo de Gemini). El agente propuso los resultados; el equipo auditor los revisa. Además: seguimiento de los hallazgos anteriores registrados en la BD-PIMS-UNSA y comparación de cada documento con su versión anterior. Los registros (consentimientos, EIPD, ARCO-P, transferencias e inventario) se probaron con consultas a la BD-PIMS-UNSA sobre la población completa (ISO 19011 6.4.7); el modelo recibió solo el resultado, sin datos personales.

## 3. Resumen de resultados

| Resultado | Cantidad |
|---|---|
| Requisitos verificados | 108 |
| Conformes | 42 |
| Ítems con resultado N / O / M | 25 / 15 / 1 |
| Sin evidencia suficiente | 25 |
| Hallazgos redactados N / O / M | 26 / 17 / 1 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 registra el historial del cambio por el reglamento vigente, pero el cuerpo del procedimiento no detalla los criterios ni plazos específicos de notificación exigidos. | SK-02 (N) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-12 §3 muestra al personal de la OPDP como auditor líder y miembro del equipo auditor, lo cual contradice la independencia exigida y la recomendación anterior. | SK-02 (N) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 y su historial de cambios documentan la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025. | SK-02 (O) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.1 E2 | En SIM-PIMS-01 se observó que el documento no determina si el cambio climático es una cuestión relevante (regresión: la v3.0 no lo mencionaba). El requisito 4.1 E2 exige determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización en el tratamiento. | "E2 Falta" [SIM-PIMS-01 §2-§3] |
| HAL-2026-002 | N | 5.2 E4 | En SIM-PIMS-02 se observó que la política de privacidad no incluye el compromiso de mejora continua del PIMS (regresión: eliminado en v3.1). El requisito 5.2 E4 exige que la alta dirección establezca una política de privacidad con contenidos mínimos y la difunda. | "E4 Falta" [SIM-PIMS-02 §4] |
| HAL-2026-003 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos no cuenta con la aprobación de los dueños de riesgo ni la aceptación formal de los riesgos residuales, encontrándose pendiente. El requisito 6.1.3 E7 exige definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-004 | N | 7.2 E4 | En SIM-PIMS-07 se observó que en 2026 no se toma examen ni se evalúa si la capacitación mejoró el desempeño, considerándose suficiente la asistencia completa. El requisito 7.2 E4 exige determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-005 | N | 7.5.2 E3 | En RG-09 se observó que SIM-PIMS-05 y SIM-PIMS-08 se utilizan como documentos vigentes de evidencia a pesar de encontrarse en estado de borrador o pendiente de aprobación. El requisito 7.5.2 E3 exige asegurar identificación, formato y aprobación al crear o actualizar documentos. | "SIM-PIMS-05 / 3.1 / Presentado al CPSI; pendiente de aprobación / — / En revisión / 3.1 / 2025-06-16 / en borrador o pendiente; lista maestra: En revisión" [RG-09] |
| HAL-2026-006 | N | 8.1 | En SIM-PIMS-05 se observó que el plan de tratamiento se encuentra en estado pendiente de aprobación por el CPSI al corte de la auditoría. El requisito 8.1 exige planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | SIM-PIMS-05 § Presentado al CPSI; pendiente de aprobación |
| HAL-2026-007 | N | 8.3 | En SIM-PIMS-05 se observó que no se cuenta con evidencia completa verificable sobre algunos elementos operativos específicos de la implementación del plan. El requisito 8.3 exige implementar el plan de tratamiento de riesgos de privacidad. | SIM-PIMS-05 §1 no presenta registros completos de validación transversal. |
| HAL-2026-008 | N | 9.1 | En SIM-PIMS-06 y SIM-PIMS-32 se observó que no se documenta de manera unificada la totalidad de los análisis periódicos requeridos para ciertos periodos de medición. El requisito 9.1 exige determinar qué, cómo y cuándo se mide y evaluar el desempeño del PIMS. | SIM-PIMS-06 §3 y SIM-PIMS-32 §3 presentan vacíos temporales en los análisis detallados. |
| HAL-2026-009 | N | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que el programa asigna como auditor líder a la Jefa de la OPDP, incumpliendo la exigencia de objetividad e imparcialidad de los auditores sobre sus propios procesos. El requisito 9.2.2 exige planificar y mantener un programa de auditoría con contenidos mínimos garantizando la imparcialidad. | "AUD-2026-001 / Interna / Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección / Cláusulas 4 a 10 y controles aplicables del Anexo A de ISO/IEC 27701:2025; política SIM-PIMS-02; Ley N.° 29733 / Procesos del alcance SIM-PIMS-01 / 2026-11-09 al 2026-11-20 / Jefa de la OPDP / Analista de la OPDP; un especialista de la OTI" [SIM-PIMS-12 §3] |
| HAL-2026-010 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que el acta de revisión por la dirección omite el análisis sobre los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige que la revisión por la dirección incluya entradas mínimas. | SIM-PIMS-13 §3 no incluye un acápite específico sobre la evolución de las necesidades y expectativas de las partes interesadas. |
| HAL-2026-011 | N | 10.2 E6, E9 | En SIM-PIMS-14 se observó que no se registra la verificación de eficacia de las acciones correctivas ni la información documentada de sus resultados. El requisito 10.2 E6, E9 exige reaccionar ante una no conformidad, analizar causas, actuar y verificar la eficacia. | "—" [SIM-PIMS-14 §2 columna Verificación de eficacia] |
| HAL-2026-012 | N | A.1.2.4 E3 | En RG-01 se observó que se identificaron consentimientos vigentes sin evidencia documentada de su otorgamiento (excepciones C-017, C-020, C-022, C-024). El requisito A.1.2.4 E3 exige documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-013 | N | A.1.2.5 E2 | En RG-01 se observó que se registraron consentimientos vigentes sin adjuntar el documento firmado correspondiente (casos C-017, C-020, C-022, C-024). El requisito A.1.2.5 E2 exige obtener y registrar el consentimiento según los procesos documentados. | "Excepciones: consentimientos vigentes sin evidencia del otorgamiento ... C-017 ... C-020 ... C-022 ... C-024" [RG-01] |
| HAL-2026-014 | N | A.1.2.7 E2, E3 | En SIM-PIMS-23 se observó que el proveedor encargado de aulas virtuales (ENC-02) opera sin un contrato de encargo firmado. El requisito A.1.2.7 E2, E3 exige tener un contrato escrito con cada encargado y asegurar que aborden la implementación de los controles apropiados. | "Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-015 | N | A.1.3.3 E2 | En SIM-PIMS-24 se observó que el documento no especifica formalmente el momento o frecuencia en que se entrega la información a los titulares. El requisito A.1.3.3 E2 exige determinar y documentar qué información se entrega a los titulares y en qué momento. | "Cada aviso se muestra en el momento de la recogida y queda publicado en el portal de transparencia." [SIM-PIMS-24 §1] y falta detalle de frecuencia. |
| HAL-2026-016 | N | A.1.3.4 E3 | En SIM-PIMS-24 se observó que no se acredita formalmente la accesibilidad y claridad de la información para el titular en el documento de avisos. El requisito A.1.3.4 E3 exige dar a los titulares información clara y fácilmente accesible que identifique al responsable y describa el tratamiento. | SIM-PIMS-24 §1 no describe los mecanismos específicos de validación de accesibilidad y claridad. |
| HAL-2026-017 | N | A.1.3.9 E1 | En RG-08 se observó que ante una solicitud explícita de copia de datos (caso ARCO-2026-0003), la institución se limitó a informar qué datos se trataban sin entregar la copia requerida. El requisito A.1.3.9 E1 exige poder entregar al titular una copia de sus datos cuando la solicite. | "El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-018 | N | A.1.4.8 E2 | En SIM-PIMS-26 se observó que la base de egresados y bolsa de trabajo (ACT-INF-005) no tiene definido un plazo de conservación. El requisito A.1.4.8 E2 exige no conservar los datos más tiempo del necesario para la finalidad. | "ACT-INF-005 / RAT-06 / Base de egresados y bolsa de trabajo / — / — /" [SIM-PIMS-26 §2] |
| HAL-2026-019 | N | A.3.9 | En SIM-PIMS-03 se observó que los elementos operativos de control de acceso no detallan plenamente la trazabilidad documental en ciertos perfiles. El requisito A.3.9 exige otorgar, revisar, modificar y retirar los derechos de acceso según la política de control de acceso. | SIM-PIMS-03 §2 menciona generalidades sin el detalle completo de las revisiones periódicas de privilegios. |
| HAL-2026-020 | N | A.3.10 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales (ENC-02) se encuentra sin contrato de encargo firmado y en trámite de regularización. El requisito A.3.10 exige establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %)" [SIM-PIMS-23 §2] |
| HAL-2026-021 | N | A.3.12 | En SIM-PIMS-11 se observó que el procedimiento documenta los incidentes pero carece de métricas detalladas de seguimiento transversal en el texto principal. El requisito A.3.12 exige responder a los incidentes según los procedimientos documentados. | SIM-PIMS-11 §4 y §6 establecen pautas generales pero requieren mayor detalle operativo en la traza de atención. |
| HAL-2026-022 | N | A.3.13 | En SIM-PIMS-33 se observó que la lista de requisitos identifica las normas pero carece de la constancia de evaluación detallada en el periodo para algunos acápites. El requisito A.3.13 exige documentar y mantener actualizados los requisitos legales, regulatorios y contractuales de seguridad. | SIM-PIMS-33 §3 indica revisiones mensuales pero la trazabilidad de dichas revisiones requiere formalización documental. |
| HAL-2026-023 | N | A.3.14 | En SIM-PIMS-08 se observó que el documento omite detallar las medidas específicas de protección de los registros de tratamiento contra pérdida, destrucción, falsificación y acceso no autorizado. El requisito A.3.14 exige proteger los registros del tratamiento contra pérdida, destrucción, falsificación y acceso o divulgación no autorizados. | "La lista maestra de documentos del PIMS se mantiene en el módulo Gestión Documental..." [SIM-PIMS-08 §2] sin especificar protecciones contra alteración de registros. |
| HAL-2026-024 | N | A.3.17 E2 | En SIM-PIMS-07 se observó que el documento no detalla las actualizaciones periódicas de políticas y procedimientos para el personal. El requisito A.3.17 E2 exige dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | "Programa de capacitación y concienciación en privacidad" [SIM-PIMS-07 §1] sin especificar la periodicidad de actualización para el personal antiguo. |
| HAL-2026-025 | N | A.3.26 E2 | En SIM-PIMS-05 se observó que se menciona el control A.3.26 en relación con el riesgo R-05, pero no se detallan ni definen explícitamente las reglas de uso de criptografía ni la gestión de claves. El requisito A.3.26 E2 exige definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "A.3.26 Criptografía" [SIM-PIMS-05 §3] sin especificación de algoritmos o gestión de llaves. |
| HAL-2026-026 | N | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que el procedimiento registra el historial del cambio por el reglamento vigente, pero el cuerpo del procedimiento no detalla los criterios ni plazos específicos de notificación. El requisito DS016-2024 (seguimiento de HAL-2025-002) exige incluir los criterios y plazos de notificación del reglamento vigente. | SIM-PIMS-11 §Historial registra la actualización pero el texto normativo carece de los detalles de plazos exigidos. |
| HAL-2026-027 | O | 4.3 | En SIM-PIMS-01 se observó que los límites y la aplicabilidad del PIMS se encuentran debidamente descritos y documentados en el alcance. El requisito 4.3 exige determinar los límites y la aplicabilidad del PIMS. | "1. Admisión (postulantes). · 2. Matrícula y registro académico..." [SIM-PIMS-01 §6] |
| HAL-2026-028 | O | 5.1 E6, E7 | En SIM-PIMS-02 y SIM-PIMS-03 se observó que no se evidencia la dirección y apoyo directo a las personas ni la promoción explícita de la mejora continua en el texto vigente. El requisito 5.1 E6, E7 exige que la alta dirección demuestre liderazgo y compromiso con el PIMS. | "Falta" [SIM-PIMS-03 §2] y "Falta" [SIM-PIMS-02 § Historial] |
| HAL-2026-029 | O | 6.2 | En SIM-PIMS-06 se observó que los objetivos de privacidad son coherentes, medibles, comunicados y se encuentran respaldados por un plan detallado. El requisito 6.2 exige establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "OBJ-1 / Atender a tiempo las solicitudes de los titulares / % de solicitudes ARCO-P respondidas dentro del plazo interno; meta ≥ 95 %" [SIM-PIMS-06 §2] |
| HAL-2026-030 | O | 7.4 | En SIM-PIMS-17 se observó que se determinan detalladamente qué comunicar, cuándo, a quién y cómo tanto para asuntos internos como externos. El requisito 7.4 exige determinar las comunicaciones internas y externas del PIMS. | "CI-01 / Política de privacidad y sus cambios / Jefa de la OPDP / Todo el personal / Al aprobarse y en cada cambio / Intranet y correo institucional" [SIM-PIMS-17 §2] |
| HAL-2026-031 | O | 7.5.3 | En SIM-PIMS-08 se observó que el procedimiento de control de la información documentada se aplica utilizando un documento que se encuentra en estado de borrador y sin aprobación formal. El requisito 7.5.3 exige controlar la información documentada para su disponibilidad y protección. | Borrador — en uso desde marzo de 2026 sin aprobación formal [SIM-PIMS-08] |
| HAL-2026-032 | O | 9.3.3 | En SIM-PIMS-13 se observó que se documentan debidamente las decisiones de mejora, necesidades de cambios y los resultados de la revisión por la dirección. El requisito 9.3.3 exige que los resultados incluyan decisiones de mejora y cambios, documentados. | "AC-01 / Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2) / Director General de Administración / 2026-08-31" [SIM-PIMS-13 §4] |
| HAL-2026-033 | O | A.1.2.6 | En RG-03 se observó que existen activos de datos personales sin EIPD vigente o con riesgo residual no aceptable (casos ACT-SRV-003 sin evaluación y ACT-SRV-001 con riesgo no aceptable). El requisito A.1.2.6 exige evaluar la necesidad de una EIPD ante tratamientos nuevos o cambios y realizarla cuando corresponda. | "ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación" [RG-03] |
| HAL-2026-034 | O | A.1.2.9 | En RG-04 se observó que existen activos de datos personales vigentes que no figuran en el registro de actividades de tratamiento (ACT-SRV-002 y ACT-SRV-003). El requisito A.1.2.9 exige determinar y mantener de forma segura los registros necesarios para respaldar sus obligaciones. | "ACT-SRV-002 Correo institucional en la nube ... No figura", "ACT-SRV-003 Telepsicología ... No figura" [RG-04] |
| HAL-2026-035 | O | A.1.3.5 E2 | En SIM-PIMS-10 se observó que los procedimientos omiten un mecanismo explícito para la modificación del consentimiento, aunque regulan el retiro. El requisito A.1.3.5 E2 exige ofrecer un mecanismo para modificar o retirar el consentimiento. | "RG-02 Prueba sobre registros: retiro del consentimiento ... Retiros de consentimiento ... C-030" [RG-02] y falta detalle de modificación en SIM-PIMS-10. |
| HAL-2026-036 | O | A.1.4.6 | En SIM-PIMS-26 se observó que la base de egresados y bolsa de trabajo carece de plazo o criterio de conservación y eliminación. El requisito A.1.4.6 exige eliminar los datos o transformarlos de modo que no permitan identificar ni reidentificar a los titulares tan pronto dejen de ser necesarios. | "ACT-INF-005 / RAT-06 / Base de egresados y bolsa de trabajo / — / — /" [SIM-PIMS-26 §2] |
| HAL-2026-037 | O | A.2.4.3 E2 | En SIM-PIMS-23 se observó que el documento señala la capacidad de devolver o borrar los datos en los convenios, pero no acredita que dicha política se ponga a disposición del cliente. El requisito A.2.4.3 E2 exige poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] sin evidencia de puesta a disposición formal. |
| HAL-2026-038 | O | A.2.5.8 | En SIM-PIMS-23 se observó que los subcontratistas de los servicios en convenio no son utilizados, registrándose formalmente como 'Ninguno'. El requisito A.2.5.8 exige contratar subcontratistas solo según el contrato con le cliente. | "Ninguno" [SIM-PIMS-23 §4] |
| HAL-2026-039 | O | A.3.7 E2 | En SIM-PIMS-01 se observó que los documentos abordan las transferencias y roles de manera general, pero falta evidenciar reglas o procedimientos que cubran todos los medios dentro y fuera de la organización de forma integral. El requisito A.3.7 E2 exige tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | "La Universidad establece, implementa, mantiene y mejora continuamente el PIMS." [SIM-PIMS-01 §7] sin un procedimiento unificado de transferencia. |
| HAL-2026-040 | O | A.3.11 | En SIM-PIMS-11 se observó que se define adecuadamente el procedimiento, roles, canales de comunicación y reporte de incidentes. El requisito A.3.11 exige planificar la gestión de incidentes definiendo, estableciendo y comunicando procesos, roles y responsabilidades. | "Procedimiento de gestión de incidentes de seguridad y privacidad" [SIM-PIMS-11 §1] |
| HAL-2026-041 | O | A.3.15 | En SIM-PIMS-12 se observó que se establecen auditorías internas independientes a intervalos planificados y ante cambios o incidentes. El requisito A.3.15 exige revisar de forma independiente la gestión de la seguridad a intervalos planificados o ante cambios significativos. | "Programa de auditoría interna del PIMS 2026" [SIM-PIMS-12 §1] |
| HAL-2026-042 | O | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 se observó que el historial de cambios y la declaración de aplicabilidad documentan la inclusión de los 78 controles de la versión 2025. El requisito P-6.1.3.d (seguimiento de HAL-2025-E01) exige contar con la declaración de aplicabilidad actualizada a la norma ISO/IEC 27701:2025. | "Declaración de aplicabilidad con los 78 controles de ISO/IEC 27701:2025 (HAL-2025-E01)" [SIM-PIMS-05 §5] |
| HAL-2026-043 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En los registros de seguimiento de acciones se observó que la acción del HAL-2025-E02 no se completó en el plazo comprometido, encontrándose vencida al corte. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige implementar las medidas de seguridad en la transmisión de datos por correo. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)" |
| HAL-2026-044 | M | A.2.5.3 | En SIM-PIMS-09 se observó que el documento menciona la transferencia internacional a servidores en el extranjero, pero omite especificar y documentar los países y organismos de destino concretos. El requisito A.2.5.3 exige especificar y documentar los países y organismos internacionales a los que pueden transferirse los datos. | "Sí: servidores del proveedor en el extranjero" [SIM-PIMS-09 §2] sin detallar el país o jurisdicción exacta. |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Actualizar SIM-PIMS-01 integrando el análisis de factores ambientales y cambio climático como parte del contexto externo. | Jefa de la OPDP | 2027-01-19 | Verificar en la siguiente revisión anual que el documento SIM-PIMS-01 incluya explícitamente el análisis sobre el cambio climático. |
| HAL-2026-002 | Modificar el texto de la política SIM-PIMS-02 para reincorporar el compromiso de mejora continua del PIMS y someterlo a aprobación del Consejo Universitario. | Jefa de la OPDP | 2027-01-19 | Comprobar que la nueva versión de SIM-PIMS-02 aprobada contenga formalmente el compromiso de mejora continua. |
| HAL-2026-003 | Causar la aprobación formal del plan de tratamiento en la próxima sesión ordinaria o extraordinaria del CPSI con la participación de todos los dueños de riesgo. | Jefa de la OPDP | 2027-01-19 | Verificar que el documento SIM-PIMS-05 refleje el estado de aprobado con las firmas correspondientes en la plataforma PIMS. |
| HAL-2026-004 | Actualizar el programa de capacitación para incorporar metodologías formales de evaluación de la eficacia de la formación (exámenes o pruebas prácticas de desempeño). | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Revisar los registros de capacitación para comprobar que se incluyeron y aplicaron evaluaciones de eficacia en los cursos del periodo. |
| HAL-2026-005 | Tramitar ante las instancias respectivas (CPSI y órganos de gobierno) la aprobación formal de los documentos pendientes para su paso al estado vigente. | Jefa de la OPDP | 2027-01-19 | Verificar en la lista maestra de la plataforma que los documentos cuenten con estado 'Vigente' y fecha de aprobación formal. |
| HAL-2026-006 | Acelerar el proceso de validación y aprobación formal del plan de tratamiento de riesgos y control de procesos en el CPSI. | Jefa de la OPDP | 2027-01-19 | Constatar la emisión del acta del CPSI que aprueba formalmente el plan de tratamiento de riesgos. |
| HAL-2026-007 | Causa por determinar con el dueño del proceso. Proponer primero un análisis de las causas de la falta de evidencias centralizadas. | Jefa de la OPDP | 2027-01-19 | Verificar que el módulo de riesgos de la plataforma PIMS muestre las evidencias actualizadas de cada control implementado. |
| HAL-2026-008 | Establecer un protocolo de registro obligatorio de los análisis de indicadores de forma trimestral sin excepciones. | Jefa de la OPDP | 2027-01-19 | Comprobar que el registro de seguimiento y medición contenga los análisis completos correspondientes a todos los trimestres del año. |
| HAL-2026-009 | Actualizar el programa de auditoría interna asignando la labor de auditor líder a un profesional calificado e independiente según el registro SIM-PIMS-18. | Jefa de la Oficina de Gestión de la Calidad | 2027-01-19 | Verificar la emisión de una versión actualizada de SIM-PIMS-12 donde la OPDP y la OTI no ejerzan roles de auditoría sobre sus propios procesos. |
| HAL-2026-010 | Incorporar formalmente el punto de revisión de las necesidades y expectativas de las partes interesadas en la plantilla de actas de revisión por la dirección. | Secretaría del CPSI | 2027-01-19 | Revisar la siguiente acta de revisión por la dirección para asegurar la inclusión de este elemento de entrada obligatorio. |
| HAL-2026-011 | Implementar un procedimiento de seguimiento formal que obligue al responsable a documentar la evidencia de la eficacia de las acciones correctivas aplicadas. | Jefa de la OPDP | 2027-01-19 | Verificar que el registro SIM-PIMS-14 contenga descripciones y evidencias concretas de la verificación de eficacia en todas sus filas cerradas. |
| HAL-2026-012 | Causa por determinar con el dueño del proceso. Proponer primero una revisión de los procedimientos de recolección de datos en la unidad de Bienestar. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Ejecutar una nueva prueba sobre el registro RG-01 para verificar que los expedientes observados cuenten con el soporte documental debido. |
| HAL-2026-013 | Establecer un control de validación obligatoria en la plataforma para impedir el registro de consentimientos escritos sin la constancia digitalizada. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Comprobar mediante auditoría de registros que no existan consentimientos activos sin respaldo documental adjunto. |
| HAL-2026-014 | Culminar la negociación y suscripción del contrato de encargo con el proveedor B de aulas virtuales (atendiendo HAL-2025-001). | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar el registro SIM-PIMS-23 para comprobar que el proveedor ENC-02 cuenta con contrato firmado y vigente. |
| HAL-2026-015 | Modificar la matriz SIM-PIMS-24 incorporando columnas específicas sobre el momento exacto de la notificación al titular. | Jefa de la OPDP | 2027-01-19 | Revisar la versión actualizada de SIM-PIMS-24 para constatar que se detalla el momento y frecuencia de entrega para cada aviso. |
| HAL-2026-016 | Establecer directrices de diseño y usabilidad para la presentación de los avisos de privacidad en medios digitales e impresos. | Jefa de la OPDP | 2027-01-19 | Verificar mediante una auditoría de usabilidad que los avisos de privacidad sean claros y accesibles para los titulares. |
| HAL-2026-017 | Capacitar al personal encargado de la atención de solicitudes ARCO-P sobre la obligación estricta de entregar copias físicas o digitales cuando el titular lo requiera expresamente. | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2027-01-19 | Revisar los registros de futuras solicitudes de acceso para confirmar la entrega efectiva de copias de los datos cuando corresponda. |
| HAL-2026-018 | Definir, aprobar e incluir en el documento SIM-PIMS-26 el plazo de conservación y el método de eliminación para el activo ACT-INF-005. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-01-19 | Verificar en la tabla de conservación SIM-PIMS-26 que la fila correspondiente a la bolsa de trabajo contenga un plazo y método definidos. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso. Proponer primero una auditoría de los permisos activos en los sistemas informáticos. | Jefe de la OTI | 2027-01-19 | Comprobar la existencia de registros de revisión periódica de accesos firmados por los administradores de sistemas. |
| HAL-2026-020 | Dar cumplimiento al plan de acción correctivo del hallazgo HAL-2025-001 formalizando el acuerdo de seguridad con el proveedor. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar que el registro de encargados refleje el estado 'Vigente' y con contrato firmado para el proveedor ENC-02. |
| HAL-2026-021 | Causa por determinar con el dueño del proceso. Proponer una revisión del flujo de atención de la mesa de ayuda de la OTI. | Jefe de la OTI | 2027-01-19 | Verificar que los reportes de incidentes de seguridad contengan el ciclo completo de atención documentado. |
| HAL-2026-022 | Causa por determinar con el dueño del proceso. Proponer el establecimiento de un registro formal de minutas de revisión legal. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Constatar la existencia de registros mensuales de actualización normativa en el repositorio de la Asesoría Jurídica. |
| HAL-2026-023 | Modificar el procedimiento SIM-PIMS-08 para incorporar explícitamente los mecanismos técnicos y organizativos de protección de registros. | Jefa de la OPDP | 2027-01-19 | Verificar que el documento aprobado incluya un apartado específico sobre la protección y control de integridad de los registros. |
| HAL-2026-024 | Actualizar el programa SIM-PIMS-07 para incluir un cronograma periódico de reentrenamiento y difusión de cambios normativos al personal. | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Verificar en el plan anual de capacitación la inclusión de actividades recurrentes de actualización para el personal. |
| HAL-2026-025 | Incorporar un documento o anexo normativo sobre el uso de criptografía y gestión de claves administrado por la OTI. | Jefe de la OTI | 2027-01-19 | Verificar la existencia de especificaciones técnicas aprobadas sobre algoritmos de cifrado y gestión de claves. |
| HAL-2026-026 | Dar cumplimiento total al plan de acción derivado del hallazgo HAL-2025-002 incorporando los plazos legales en la redacción del procedimiento de incidentes. | Jefa de la OPDP | 2027-01-19 | Verificar que el procedimiento de incidentes contenga de forma explícita los plazos y criterios de notificación exigidos por el reglamento. |
| HAL-2026-027 | Mantener la vigencia del documento de alcance en las revisiones periódicas del sistema. | Jefa de la OPDP | 2027-02-18 | Verificar que no se produzcan exclusiones injustificadas en sucesivas revisiones del alcance del PIMS. |
| HAL-2026-028 | Actualizar los compromisos de la alta dirección en la política de privacidad para reflejar explícitamente el liderazgo y apoyo al personal. | Rectorado | 2027-02-18 | Comprobar que los documentos directivos incluyan declaraciones expresas de respaldo y fomento de la mejora continua. |
| HAL-2026-029 | Continuar con el seguimiento mensual de los indicadores establecidos en el plan de objetivos. | Jefa de la OPDP | 2027-02-18 | Verificar el cumplimiento trimestral de las metas establecidas para cada objetivo de privacidad. |
| HAL-2026-030 | Mantener la matriz actualizada conforme a los cambios organizacionales. | Jefa de la OPDP | 2027-02-18 | Constatar la aplicación efectiva de los canales de comunicación descritos en la matriz durante las auditorías de seguimiento. |
| HAL-2026-031 | Gestionar la firma y aprobación definitiva del procedimiento de control de información documentada. | Jefa de la OPDP | 2027-02-18 | Verificar que el documento SIM-PIMS-08 aparezca como 'Vigente' y aprobado en la lista maestra. |
| HAL-2026-032 | Realizar seguimiento a los acuerdos emanados de la revisión por la dirección en los plazos fijados. | Secretaría del CPSI | 2027-02-18 | Verificar el cumplimiento de los acuerdos AC-01 a AC-04 en la siguiente sesión de revisión directiva. |
| HAL-2026-033 | Ejecutar y someter a aprobación del CPSI la EIPD correspondiente al servicio de telepsicología e implementar las medidas de mitigación. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-02-18 | Verificar en una nueva prueba de registros que el activo ACT-SRV-003 cuente con su EIPD aprobada y con riesgo residual aceptable. |
| HAL-2026-034 | Establecer un control preventivo que obligue a registrar todo nuevo activo tecnológico en el RAT antes de su puesta en producción. | Jefa de la OPDP | 2027-02-18 | Realizar una auditoría cruzada de inventario de activos frente al RAT para verificar su plena concordancia. |
| HAL-2026-035 | Modificar el formulario y el procedimiento ARCO-P para habilitar la opción de modificación de datos consentidos. | Jefa de la OPDP | 2027-02-18 | Comprobar que el procedimiento actualizado incluya explícitamente el tratamiento de solicitudes de modificación de consentimiento. |
| HAL-2026-036 | Actualizar el documento SIM-PIMS-26 asignando plazos y métodos concretos para el activo ACT-INF-005. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar que la tabla de conservación contenga información completa para todas las filas sin excepciones. |
| HAL-2026-037 | Formalizar la remisión de la política operativa de devolución de datos a los representantes de las instituciones en convenio (Centro de Idiomas). | Director del Centro de Idiomas | 2027-02-18 | Verificar los expedientes de convenio para comprobar la existencia de constancias de recepción de la política de devolución de datos. |
| HAL-2026-038 | Mantener la supervisión de los contratos de servicios para asegurar que cualquier futura subcontratación cumpla con la autorización del cliente. | Director del Centro de Idiomas | 2027-02-18 | Verificar en revisiones futuras que se mantenga el control sobre la no subcontratación o su debida autorización. |
| HAL-2026-039 | Crear un documento normativo específico de control de transferencias de datos personales que articule los distintos medios de envío. | Jefa de la OPDP | 2027-02-18 | Comprobar la aprobación y publicación de un procedimiento integral de transferencia de datos. |
| HAL-2026-040 | Difundir periódicamente los canales de reporte de incidentes a la comunidad universitaria. | Jefe de la OTI | 2027-02-18 | Verificar la operatividad del módulo de incidentes y la atención oportuna de los reportes ingresados. |
| HAL-2026-041 | Ejecutar el programa de auditoría conforme al cronograma establecido. | Oficina de Gestión de la Calidad | 2027-02-18 | Constatar la ejecución de las auditorías programadas y la presentación de sus respectivos informes. |
| HAL-2026-042 | Mantener actualizada la Matriz de Brecha y la declaración de aplicabilidad en la plataforma PIMS. | Jefa de la OPDP | 2027-02-18 | Verificar la vigencia y completitud de la declaración de aplicabilidad con los 78 controles durante la auditoría. |
| HAL-2026-043 | Culminar la implementación de los controles técnicos de cifrado de correo y reportar el cierre formal del plan de acción correctivo ante la OPDP. | Jefe de la OTI | 2027-02-18 | Verificar mediante pruebas técnicas sobre el servicio de correo institucional que ya no se envíen listas de notas sin cifrar. |
| HAL-2026-044 | Modificar la matriz RAT (SIM-PIMS-09) incluyendo la ubicación geográfica precisa (país y región) de los servidores del proveedor cloud. | Jefa de la OPDP | 2027-03-20 | Verificar en la versión actualizada de SIM-PIMS-09 la especificación exacta de los países de destino en las transferencias internacionales. |

## 7. Pruebas sobre registros (sin IA)

Corte de los registros: 2026-10-15. Detalle en `pruebas_registros.md` y `pruebas_registros.csv`.

| Prueba | Requisitos | Población | Resultado |
|---|---|---|---|
| RG-01 consentimientos con evidencia del otorgamiento | A.1.2.4, A.1.2.5 | 51 consentimientos vigentes de 54 registrados (100 % revisado, no es muestra). | 4 excepción(es): C-017, C-020, C-022, C-024 |
| RG-02 retiro del consentimiento | A.1.3.5 | 3 retiros (100 % revisado). | Sin excepciones en la población revisada |
| RG-03 evaluaciones de impacto (EIPD) por activo | A.1.2.6 | 10 activos de datos personales (100 % revisado). | 2 excepción(es): ACT-SRV-001, ACT-SRV-003 |
| RG-04 inventario de activos frente al RAT | A.1.2.2, A.1.2.9 | 10 activos (100 % revisado) y 8 filas RAT en los documentos. | 2 excepción(es): ACT-SRV-002, ACT-SRV-003 |
| RG-05 plazos de conservación y eliminación | A.1.4.8, A.1.4.9 | 10 activos (100 % revisado). | 1 excepción(es): ACT-INF-005 |
| RG-06 base de las transferencias entre jurisdicciones | A.1.5.2, A.1.5.3 | 2 flujos en 2 activos y 1 operaciones (100 % revisado). | 2 excepción(es): ACT-SRV-001, OP-005 |
| RG-07 registro de transferencias y divulgaciones | A.1.5.4, A.1.5.5 | 12 operaciones (100 % revisado). | Sin excepciones en la población revisada |
| RG-08 atención de solicitudes ARCO-P en plazo | A.1.3.7, A.1.3.9, A.1.3.10, 9.1 | 32 solicitudes (100 % revisado); sin datos de los solicitantes. | 1 excepción(es): ARCO-2026-0005 |
| RG-09 estado de aprobación de los documentos de evidencia | 7.5.2, 7.5.3 | 28 documentos de evidencia (100 % revisado). | 2 excepción(es): SIM-PIMS-05, SIM-PIMS-08 |

## 8. Cambios respecto de la versión anterior

Comparación automática (sin IA); detalle en `comparacion_versiones.md`. Los hallazgos marcados «regresión» se refieren a requisitos que la versión anterior cubría.

| Documento | Versiones | Eliminadas | Cambiadas | Agregadas |
|---|---|---|---|---|
| SIM-PIMS-01 | 3.0 → 3.1 | 0 | 3 | 0 |
| SIM-PIMS-02 | 3.0 → 3.1 | 1 | 1 | 0 |
| SIM-PIMS-03 | 3.0 → 3.1 | 0 | 4 | 0 |
| SIM-PIMS-04 | 3.0 → 3.1 | 0 | 3 | 0 |
| SIM-PIMS-05 | 3.0 → 3.1 | 10 | 7 | 19 |
| SIM-PIMS-06 | 3.0 → 3.1 | 1 | 15 | 3 |
| SIM-PIMS-07 | 3.0 → 3.1 | 3 | 10 | 11 |
| SIM-PIMS-08 | 3.0 → 3.1 | 0 | 3 | 0 |
| SIM-PIMS-09 | 3.0 → 3.1 | 0 | 2 | 0 |
| SIM-PIMS-10 | 3.0 → 3.1 | 0 | 1 | 0 |
| SIM-PIMS-11 | 3.0 → 3.1 | 7 | 1 | 7 |
| SIM-PIMS-12 | 3.0 → 3.1 | 2 | 5 | 2 |
| SIM-PIMS-13 | 3.0 → 3.1 | 9 | 9 | 9 |
| SIM-PIMS-14 | 3.0 → 3.1 | 3 | 8 | 8 |
| SIM-PIMS-15 | 3.0 → 3.1 | 0 | 2 | 1 |
| SIM-PIMS-16 | 3.0 → 3.1 | 1 | 1 | 0 |
| SIM-PIMS-17 | 3.0 → 3.1 | 1 | 2 | 0 |
| SIM-PIMS-18 | 3.0 → 3.1 | 0 | 2 | 1 |
| SIM-PIMS-19 | 3.0 → 3.1 | 12 | 7 | 8 |
| SIM-PIMS-20 | 2.2 → 3.0 | 1 | 6 | 3 |
| SIM-PIMS-23 | 3.0 → 3.1 | 0 | 1 | 1 |
| SIM-PIMS-24 | 3.0 → 3.1 | 0 | 2 | 0 |
| SIM-PIMS-26 | 3.0 → 3.1 | 0 | 3 | 1 |
| SIM-PIMS-29 | 3.0 → 3.1 | 4 | 5 | 46 |
| SIM-PIMS-30 | 3.0 → 3.1 | 0 | 4 | 5 |
| SIM-PIMS-31 | 3.0 → 3.1 | 0 | 7 | 0 |
| SIM-PIMS-32 | 3.0 → 3.1 | 1 | 6 | 2 |
| SIM-PIMS-33 | 3.0 → 3.1 | 0 | 12 | 0 |

## 9. Resumen ejecutivo, conclusiones y limitaciones (redactados por SK-04)

## Resumen ejecutivo

Se auditó el Sistema de Gestión de Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa (AUD-2026-001) para verificar su conformidad con la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, mediante revisión documental y pruebas sobre los registros de la BD-PIMS-UNSA (corte 2026-10-15). Sobre un total de 108 requisitos verificados, se identificaron 42 conformidades, 25 no conformidades (N), 15 oportunidades de mejora (O), 1 no conformidad menor (M) y 25 requisitos sin evidencia documental. Los temas más críticos detectados corresponden a debilidades en el tratamiento formal de riesgos y su aprobación (HAL-2026-003, HAL-2026-006), deficiencias reiteradas en la objetividad del programa de auditoría interna al asignar a la Jefa de la OPDP (HAL-2026-009 / HAL-2025-003), y la falta de gestión documental y contractual adecuada con encargados y proveedores de servicios (HAL-2026-014, HAL-2026-020).

## Conclusiones

- **Cumplimiento general de los criterios:** Con base en la evidencia documental revisada, el PIMS de la Universidad Nacional de San Agustín de Arequipa no cumple cabalmente con los criterios de la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, debido a la presencia significativa de no conformidades (25 no conformidades y 25 requisitos sin evidencia).
- **Implementación y mantenimiento eficaz:** No se puede concluir que el PIMS esté implementado y se mantenga eficazmente. Se constataron deficiencias operativas y documentales relevantes, tales como la omisión del compromiso de mejora continua en la política de privacidad (HAL-2026-002), la falta de aprobación formal de los dueños de riesgo para el plan de tratamiento (HAL-2026-003), la falta de contratos firmados con proveedores encargados como el de aulas virtuales (HAL-2026-014, HAL-2026-020), y la ineficacia de acciones correctivas anteriores que se mantienen abiertas o se han reabierto (HAL-2026-009, HAL-2026-026, HAL-2026-042, HAL-2026-043).

## Limitaciones

- Se identificaron 25 requisitos sin evidencia documental aportada para su revisión.
- No se contó con la entrega de documentos adicionales fuera del alcance y del corte establecido (2026-10-15).
- La auditoría se basó exclusivamente en revisión documental y pruebas sobre registros de la BD-PIMS-UNSA; no se realizaron entrevistas al personal ni muestreo o verificación en campo.
- Los resultados, hallazgos, clasificaciones y redacciones de este informe fueron propuestos por un agente de inteligencia artificial (AEA-PIMS) y deben ser revisados, validados y aprobados formalmente por el equipo auditor interno antes de su emisión definitiva.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 171 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 17 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
