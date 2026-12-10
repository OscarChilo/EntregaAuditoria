# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 181 observaciones (ver `verificacion.md`).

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
| Conformes | 47 |
| Ítems con resultado N / O / M | 17 / 17 / 0 |
| Sin evidencia suficiente | 23 |
| Hallazgos redactados N / O / M | 17 / 20 / 0 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 §1 e historial de cambios demuestran la actualización del procedimiento de incidentes conforme al reglamento vigente (HAL-2025-002). | SK-02 (O) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-12 §3 programa a la Jefa de la OPDP como auditora líder y a un analista de la OPDP como equipo auditor, contradiciendo la independencia de auditores frente a la OPDP (reabre HAL-2025-003). | SK-02 (N) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 e historial de cambios demuestran la incorporación de los 78 controles del Anexo A de ISO/IEC 27701:2025 (HAL-2025-E01). | SK-02 (O) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.1 E2 | En SIM-PIMS-01 se observó que el documento no determina si el cambio climático es una cuestión relevante para el PIMS. El requisito 4.1 exige determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización en el tratamiento. | E2 Falta [SIM-PIMS-01] |
| HAL-2026-002 | N | 4.3 | En SIM-PIMS-01 se observó que hay elementos sin evidencia verificable (E4). El requisito 4.3 exige determinar los límites y la aplicabilidad del PIMS. | E4 Respalda ← "Archivo: SIM-PIMS-01_contexto_y_alcance_v3.1_2026.md" [SIM-PIMS-01] |
| HAL-2026-003 | N | 5.2 E4 | En SIM-PIMS-02 se observó que la política de privacidad omite en su sección de compromisos el requisito de mejora continua del PIMS (regresor respecto a la v3.0). El requisito 5.2 exige que la alta dirección establezca una política de privacidad con contenidos mínimos y la difunda. | "Eliminado: «- **Mejorar continuamente** el PIMS con los resultados de las auditorías, la revisión por la dirección y las acciones correctivas.»" [SIM-PIMS-02 cambios respecto de la versión anterior] |
| HAL-2026-004 | N | 5.3 E3 | En SIM-PIMS-03 se observó que no se asigna ni comunica explícitamente el rol responsable de informar a la alta dirección sobre el desempeño del PIMS. El requisito 5.3 exige que la alta dirección asigne y comunique responsabilidades y autoridades, incluidas dos específicas. | E3 Falta [SIM-PIMS-03 §2] |
| HAL-2026-005 | N | 6.1.3 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos está presentado al CPSI pero pendiente de aprobación formal y firma de los dueños de riesgo. El requisito 6.1.3 exige definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-006 | N | 6.2 | En SIM-PIMS-06 se observó que existen elementos sin evidencia verificable (E7). El requisito 6.2 exige establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | E7 Respalda ← " / OBJ-1 / Atender a tiempo las solicitudes de los titulares / % de solicitudes ARCO-P respondidas dentro del plazo interno; meta ≥ 95 % / Implementar la mesa de partes digital ARCO-P en la plataforma PIMS / 1 analista de la OPDP / Jefa de la OPDP / 2026-06-30 / " [SIM-PIMS-06 §2] |
| HAL-2026-007 | N | 7.5.2 E3 | En SIM-PIMS-05 y SIM-PIMS-08 se observó que operan sin la aprobación formal requerida por el procedimiento. El requisito 7.5.2 exige asegurar la identificación, formato y aprobación al crear o actualizar documentos. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05] |
| HAL-2026-008 | N | 7.5.3 E5 | En SIM-PIMS-08 se observó que se aplica y utiliza en estado de borrador sin la aprobación formal establecida en el control documental. El requisito 7.5.3 exige controlar la información documentada para su disponibilidad y protección. | "Borrador en uso desde marzo de 2026" [SIM-PIMS-08] |
| HAL-2026-009 | N | 8.1 E5 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales (ENC-02) opera sin contrato de encargo firmado (HAL-2025-001). El requisito 8.1 exige planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %)" [SIM-PIMS-23 §2] |
| HAL-2026-010 | N | 8.3 E1 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos se encuentra pendiente de aprobación por el CPSI. El requisito 8.3 exige implementar el plan de tratamiento de riesgos de privacidad. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05] |
| HAL-2026-011 | N | 10.2 E6 | En SIM-PIMS-14 se observó que el registro de no conformidades carece de la verificación de eficacia de las acciones correctivas implementadas para las no conformidades de 2026 (E6 sin verificar). El requisito 10.2 exige reaccionar ante una no conformidad, analizar causas, actuar y verificar la eficacia. | E6 Falta [SIM-PIMS-14 §2] |
| HAL-2026-012 | N | A.1.2.4 E3 | En SIM-PIMS-21 y RG-01 se observó que se registraron 4 consentimientos vigentes de salud y socioeconómicos sin el formulario firmado adjunto. El requisito A.1.2.4 exige documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | E3 Falta [SIM-PIMS-21] |
| HAL-2026-013 | N | A.1.2.5 E2 | En RG-01 se observó que se identificaron 4 consentimientos de salud y socioeconómicos registrados sin el documento firmado adjunto. El requisito A.1.2.5 exige obtener y registrar el consentimiento según los procesos documentados. | "Excepciones: consentimientos vigentes sin evidencia del otorgamiento / C-017 / Salud y socioeconómicos / Consentimiento expreso por escrito / AV-03 v3.0 / 2026-03-11 / Presencial / — / Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-014 | N | A.1.2.7 E2, E3 | En SIM-PIMS-23 y RG-03 se observó que el proveedor B de aulas virtuales (ACT-SRV-001) trata datos sin un contrato de encargo firmado. El requisito A.1.2.7 exige tener un contrato escrito con cada encargado que utilice y asegurar que esos contratos aborden la implementación de los controles apropiados del Anexo A. | "ENC-02 / Proveedor B de aulas virtuales (simulado) / Plataforma de aulas virtuales / ACT-SRV-001 / 2025-02-03 / — / Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-015 | N | A.1.3.9 E1 | En RG-08 se observó que en la solicitud ARCO-2026-0003 se registró que el titular pidió copia de sus datos y solo se le informó qué datos se trataban, sin entregar copia. El requisito A.1.3.9 exige poder entregar al titular una copia de sus datos cuando la solicite. | "ARCO-2026-0003 / Acceso / Gestión de personal / 2026-01-16 / 2026-01-30 / 10 / Atendida en plazo / El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-016 | N | A.1.5.2 E1 | En RG-06 se observó que el flujo transfronterizo de la plataforma de aulas virtuales figura como pendiente de documentar. El requisito A.1.5.2 exige identificar y documentar la base para transferencias entre jurisdicciones. | [RG-06] "ACT-SRV-001 / Plataforma de aulas virtuales en la nube / Estados Unidos (simulado) / Proveedor de la plataforma (encargado) / Pendiente de documentar" |
| HAL-2026-017 | N | A.3.7 | En SIM-PIMS-17 se observó que establece las comunicaciones pero carece de un procedimiento detallado que cubra todos los medios de transferencia de datos personales dentro y fuera de la organización. El requisito A.3.7 exige tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | "Tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa." [SIM-PIMS-17 §1] |
| HAL-2026-018 | O | 7.2 E4 | En SIM-PIMS-07 se observó que el procedimiento establece que no se evalúa si la capacitación mejoró el desempeño y se limita a registrar la asistencia. El requisito 7.2 exige determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso" [SIM-PIMS-07 §3] |
| HAL-2026-019 | O | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que existen elementos sin evidencia verificable. El requisito 9.2.2 exige planificar y mantener un programa de auditoría con contenidos mínimos. | E3 Respalda ← " / Código / Tipo / Objetivo / Criterios / Alcance / Fechas / Auditor líder / Equipo auditor / " [SIM-PIMS-12 §3] |
| HAL-2026-020 | O | 9.3.2 E3 | En SIM-PIMS-13 se observó que el acta de revisión por la dirección no incluye los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 exige que la revisión por la dirección incluya entradas mínimas. | E3 Falta [SIM-PIMS-13 §3] |
| HAL-2026-021 | O | 9.3.3 | En SIM-PIMS-13 se observó que los resultados de la revisión incluyen decisiones de mejora y cambios, documentados adecuadamente. El requisito 9.3.3 exige que los resultados incluyan decisiones de mejora y cambios, documentados. | " / AC-01 / Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2) / Director General de Administración / 2026-08-31 / " [SIM-PIMS-13 §4] |
| HAL-2026-022 | O | A.1.3.5 E2 | En SIM-PIMS-10 se observó que los procedimientos y registros cubren el retiro del consentimiento pero no detallan un mecanismo específico para su modificación. El requisito A.1.3.5 exige ofrecer un mecanismo para modificar o retirar el consentimiento. | E2 Falta [SIM-PIMS-10] |
| HAL-2026-023 | O | A.1.4.2 E2 | En SIM-PIMS-02 se observó que no se documentan objetivos o mecanismos específicos de limitación para todos los procesos. El requisito A.1.4.2 exige limitar la recolección al mínimo relevante, proporcional y necesario. | E2 Falta |
| HAL-2026-024 | O | A.1.4.3 E2 | En SIM-PIMS-02 se observó que falta documentar mecanismos específicos de limitación del tratamiento. El requisito A.1.4.3 exige limitar el tratamiento a lo adecuado, relevante y necesario. | E2 Falta |
| HAL-2026-025 | O | A.1.4.4 E2 | En SIM-PIMS-02 se observó que no se detalla el aseguramiento documentado de la exactitud durante el ciclo de vida. El requisito A.1.4.4 exige asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | E2 Falta |
| HAL-2026-026 | O | A.2.4.3 E2 | En SIM-PIMS-23 se observó que no acredita que la política de devolución, transferencia o eliminación se ponga a disposición del cliente. El requisito A.2.4.3 exige poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | E2 Falta [SIM-PIMS-23 §4] |
| HAL-2026-027 | O | A.3.5 | En SIM-PIMS-01 se observó que no detalla un esquema completo de clasificación de la información que considere los datos personales y sus dimensiones. El requisito A.3.5 exige clasificar la información según sus necesidades de seguridad, considerando los datos personales. | E1 Respalda ← " / Clasificación / Uso interno / " [SIM-PIMS-01 § Tabla] |
| HAL-2026-028 | O | A.3.8 | En SIM-PIMS-05 se observó que los documentos evaluados no detallan el procedimiento completo de ciclo de vida de las identidades. El requisito A.3.8 exige gestionar el ciclo de vida completo de las identidades relacionadas con el tratamiento. | E1 Respalda ← "A.3.8 Gestión de identidades, A.3.23 Autenticación segura (doble factor)" [SIM-PIMS-05 §3] |
| HAL-2026-029 | O | A.3.10 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales opera temporalmente sin contrato de encargo firmado. El requisito A.3.10 exige establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %)" [SIM-PIMS-23 §2] |
| HAL-2026-030 | O | A.3.14 | En SIM-PIMS-14 se observó que existen debilidades en la protección de registros físicos (fichas socioeconómicas en armario sin llave), lo que muestra una protección incompleta. El requisito A.3.14 exige proteger los registros del tratamiento contra pérdida, destrucción, falsificación y acceso o divulgación no autorizados. | E1 Respalda ← "Los registros del PIMS (asistencias, solicitudes ARCO-P, incidentes, auditorías) se protegen contra modificaciones con la bitácora de seguridad de la plataforma." [SIM-PIMS-08 §5] |
| HAL-2026-031 | O | A.3.17 | En SIM-PIMS-07 se observó que existen elementos sin evidencia verificable. El requisito A.3.17 exige dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | E3 Respalda ← " / Perfil / Competencia requerida / Cómo se acredita / " [SIM-PIMS-07 §2] |
| HAL-2026-032 | O | A.3.23 E2 | En SIM-PIMS-05 se observó que confirma la autenticación segura para el riesgo R-01 pero no detalla su aplicación general según las restricciones de acceso. El requisito A.3.23 exige implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | E2 Falta [SIM-PIMS-05 §5] |
| HAL-2026-033 | O | A.3.24 E2 | En SIM-PIMS-08 se observó que menciona las copias de seguridad diarias pero no detalla las pruebas regulares de restauración. El requisito A.3.24 exige mantener y probar con regularidad copias de seguridad de los datos y sistemas. | E2 Falta [SIM-PIMS-08 §4] |
| HAL-2026-034 | O | A.3.25 E3 | En SIM-PIMS-08 se observó que registra y protege la actividad mediante bitácoras pero no detalla su análisis periódico. El requisito A.3.25 exige generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | E3 Falta [SIM-PIMS-08 §5] |
| HAL-2026-035 | O | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que el procedimiento de incidentes fue actualizado conforme al reglamento vigente (HAL-2025-002). El requisito DS016-2024 exige la inclusión de criterios y plazos de notificación. | E2 Respalda ← "Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales..." [SIM-PIMS-11 §1] |
| HAL-2026-036 | O | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 se observó que se incorporaron los 78 controles del Anexo A de ISO/IEC 27701:2025 (HAL-2025-E01). El requisito P-6.1.3.d exige la actualización de la declaración de aplicabilidad. | E2 Respalda ← "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS..." [SIM-PIMS-05 §5] |
| HAL-2026-037 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En core_auditactionplan se observó que la acción del HAL-2025-E02 no se completó en el plazo comprometido. El requisito A.7.4.9 exige corregir el envío de listas de notas sin cifrar. | E1 Falta: Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Revisar con el equipo de la OPDP la inclusión de factores ambientales externos en la determinación del contexto. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en la siguiente revisión anual que el documento SIM-PIMS-01 incluye la cuestión del cambio climático. |
| HAL-2026-002 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar la disponibilidad del archivo en la lista maestra. |
| HAL-2026-003 | Actualizar el texto de la política de privacidad para reincorporar el compromiso explícito de mejora continua. | Consejo Universitario | 2027-01-19 | Verificar que la siguiente versión de SIM-PIMS-02 incluya explícitamente el compromiso de mejora continua. |
| HAL-2026-004 | Actualizar SIM-PIMS-03 y la resolución de designación para incluir explícitamente la responsabilidad de informar a la alta dirección. | Rectorado | 2027-01-19 | Verificar la existencia del rol asignado en la matriz de responsabilidades y su comunicación. |
| HAL-2026-005 | Establecer un flujo automatizado o de seguimiento estricto para la firma de planes de tratamiento de riesgos. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar que el plan de tratamiento cuente con las firmas y la aprobación formal en el registro. |
| HAL-2026-006 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar la disponibilidad y correcto registro del archivo de objetivos. |
| HAL-2026-007 | Completar el circuito de revisión y aprobación del procedimiento de control documental y del plan de tratamiento de riesgos. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar que los documentos cuenten con el registro de aprobación en la lista maestra. |
| HAL-2026-008 | Revisar los cuellos de botella en el proceso de aprobación de la información documentada. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar el cambio de estado de borrador a vigente en la lista maestra. |
| HAL-2026-009 | Priorizar y concluir la suscripción del contrato de encargo con el proveedor B de aulas virtuales. | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la firma y registro del contrato de encargo en el sistema. |
| HAL-2026-010 | Asegurar que los plazos de presentación de planes coincidan con las fechas de sesión del comité para evitar demoras. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar la aprobación del documento en el acta del CPSI. |
| HAL-2026-011 | Actualizar el procedimiento de gestión de no conformidades para hacer obligatoria la inclusión del campo de verificación de eficacia. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Revisar el registro de no conformidades para comprobar que todas las acciones cerradas cuentan con la verificación de eficacia documentada. |
| HAL-2026-012 | Implementar validaciones obligatorias en el sistema para impedir el registro de consentimientos sin adjuntar el documento firmado. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar mediante una nueva consulta al registro que no existan consentimientos vigentes sin soporte documental. |
| HAL-2026-013 | Capacitar al personal de recepción en la obligatoriedad de adjuntar el documento firmado al sistema. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Comprobar en el registro de consentimientos la regularización de las excepciones encontradas. |
| HAL-2026-014 | Acelerar la suscripción del contrato de encargo con el proveedor B conforme al plan de acción HAL-2025-001. | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la suscripción y registro del contrato de encargo con el proveedor. |
| HAL-2026-015 | Actualizar la directriz interna de atención de derechos de acceso para asegurar que se entregue copia efectiva cuando el titular lo requiera expresamente. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Auditar las subsiguientes respuestas de acceso para verificar la efectiva entrega de copias. |
| HAL-2026-016 | Formalizar la documentación de los flujos transfronterizos en el inventario de activos y operaciones. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en el registro de transferencias que el estado pase de pendiente a documentado. |
| HAL-2026-017 | Actualizar la matriz y los procedimientos de comunicación para abarcar de manera integral todos los canales de transferencia. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Revisar la actualización de la matriz de comunicaciones en la siguiente revisión periódica. |
| HAL-2026-018 | Modificar el plan de capacitación para reintroducir metodologías de evaluación de eficacia y asimilación de conocimientos. | Unidad de Recursos Humanos | 2027-02-18 | Verificar la incorporación de evaluaciones de eficacia en los registros de capacitación posteriores. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso | Oficina de Gestión de la Calidad | 2027-02-18 | Verificar la disponibilidad de los registros del programa de auditoría. |
| HAL-2026-020 | Actualizar la plantilla de actas de revisión por la dirección para asegurar el cumplimiento de todas las entradas mínimas exigidas por la norma. | Secretaría del CPSI | 2027-02-18 | Comprobar que la siguiente acta de revisión por la dirección incluya explícitamente el análisis de las partes interesadas. |
| HAL-2026-021 | Causa por determinar con el dueño del proceso | Secretaría del CPSI | 2027-02-18 | Verificar el cumplimiento de los acuerdos de mejora en los plazos previstos. |
| HAL-2026-022 | Actualizar el procedimiento ARCO-P y los canales digitales para incluir explícitamente un mecanismo de modificación de consentimientos. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la implementación técnica del mecanismo de modificación en la plataforma PIMS. |
| HAL-2026-023 | Documentar directrices específicas de limitación de recolección para cada proceso incluido en el alcance del PIMS. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la inclusión de criterios de limitación en la documentación de los procesos. |
| HAL-2026-024 | Elaborar instrucciones operativas de limitación de tratamiento para los dueños de proceso. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la existencia de controles de limitación de tratamiento en los sistemas evaluados. |
| HAL-2026-025 | Incorporar procedimientos de validación y actualización en las fases del ciclo de vida de los datos personales. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar el cumplimiento de las revisiones de exactitud en los registros. |
| HAL-2026-026 | Actualizar los anexos de los convenios del Centro de Idiomas para explicitar la disponibilidad de la política de eliminación de datos. | Director del Centro de Idiomas | 2027-02-18 | Verificar que los convenios incluyan la constancia de entrega de la política a los clientes. |
| HAL-2026-027 | Actualizar la política de clasificación de la información para integrar explícitamente las categorías de privacidad. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la aplicación del nuevo esquema de clasificación en la documentación institucional. |
| HAL-2026-028 | Desarrollar la documentación técnica del ciclo de vida de identidades en coordinación con la OTI y Recursos Humanos. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Comprobar la existencia del procedimiento operativo de gestión de identidades. |
| HAL-2026-029 | Concluir la tramitación y firma del contrato de encargo con el proveedor de aulas virtuales. | Oficina de Asesoría Jurídica | 2027-02-18 | Verificar el registro del contrato firmado en el repositorio legal. |
| HAL-2026-030 | Implementar un plan de digitalización y resguardo seguro para todos los archivos físicos con datos sensibles. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-02-18 | Inspeccionar físicamente las áreas de archivo para comprobar la correcta custodia bajo llave. |
| HAL-2026-031 | Causa por determinar con el dueño del proceso | Unidad de Recursos Humanos | 2027-02-18 | Verificar los reportes de asistencia a las actividades de concienciación. |
| HAL-2026-032 | Ampliar el alcance de los procedimientos de autenticación robusta más allá del sistema académico. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Verificar la implementación de doble factor en los sistemas críticos adicionales. |
| HAL-2026-033 | Documentar un protocolo de pruebas periódicas de recuperación de respaldos de información. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Revisar los registros de ejecución de las pruebas de restauración. |
| HAL-2026-034 | Documentar la frecuencia y responsabilidad del análisis de los registros de actividad del sistema. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Verificar la existencia de informes periódicos de revisión de bitácoras. |
| HAL-2026-035 | Ninguna acción correctiva adicional requerida tras el cierre del hallazgo anterior. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Comprobar la correcta aplicación del procedimiento ante la ocurrencia de incidentes. |
| HAL-2026-036 | Ninguna acción correctiva adicional requerida tras la formalización de la declaración de aplicabilidad. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la operatividad de los controles actualizados en los procesos. |
| HAL-2026-037 | Concluir la habilitación de carpetas compartidas cifradas y exigir el cumplimiento de la regla de envío seguro. | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Verificar el cierre de la acción correctiva y realizar pruebas aleatorias de envío seguro de calificaciones. |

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

Durante la auditoría interna AUD-2026-001, se verificó la conformidad del PIMS de la Universidad Nacional de San Agustín de Arequipa con la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, abarcando 108 requisitos en total mediante revisión documental y pruebas sobre los registros de la BD-PIMS-UNSA (corte 2026-10-15). Como resultado de la evaluación, se identificaron 47 conformidades, 17 no conformidades (N), 17 observaciones (O), 0 oportunidades de mejora (M) y 23 requisitos sin evidencia. Los temas más críticos detectados corresponden a deficiencias en la aprobación formal de planes de tratamiento de riesgos y documentos normativos, la gestión y formalización de contratos con encargados (proveedores) de tratamiento de datos, y la falta de verificación de eficacia en las acciones correctivas y de cumplimiento en los derechos ARCO y flujos transfronterizos.

## Conclusiones

- **Conformidad parcial con los criterios:** Con base en la evidencia documental revisada, el PIMS demuestra conformidad en 47 de los requisitos evaluados; sin embargo, la presencia de 17 no conformidades y 23 requisitos sin evidencia indica que el sistema aún no cumple plenamente con todos los criterios de las cláusulas 4 a 10 y del Anexo A de ISO/IEC 27701:2025 (como se evidencia en HAL-2026-001 a HAL-2026-017).
- **Implementación y eficacia del PIMS:** Si bien diversos procesos se encuentran documentados y en operación, la evidencia revisada muestra debilidades significativas en la implementación efectiva de los controles y en la verificación de sus resultados. Esto se refleja en la reabtura o persistencia de hallazgos anteriores (tales como HAL-2026-009, HAL-2026-035, HAL-2026-036 y HAL-2026-037), la falta de firmas y aprobaciones formales en documentos y planes (HAL-2026-005, HAL-2026-007, HAL-2026-008, HAL-2026-010), y la ausencia de verificación de eficacia en las acciones correctivas (HAL-2026-011). Por lo tanto, no es posible concluir que el PIMS se mantenga y opere con plena eficacia en el ámbito auditado.

## Limitaciones

- Se identificaron 23 requisitos «Sin evidencia» (A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.5.2, A.2.5.3, A.2.5.4, A.2.5.5, A.2.5.6, A.2.5.9, A.3.6, A.3.9, A.3.18, A.3.19, A.3.20, A.3.21, A.3.22, A.3.26, A.3.27, A.3.28, A.3.29, A.3.30 y A.3.31) para los cuales no se aportaron los documentos correspondientes durante la evaluación.
- La auditoría se basó exclusivamente en la revisión documental y en las pruebas sobre los registros de la BD-PIMS-UNSA con corte al 2026-10-15; **no se realizaron entrevistas al personal ni muestreo o verificaciones en campo**.
- Los resultados, hallazgos, clasificaciones y planes de acción contenidos en este informe son una **propuesta** generada por un agente de inteligencia artificial (AEA-PIMS) con base en los datos y documentos provistos, y **deben ser revisados, ratificados y decididos formalmente por el equipo auditor interno**.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 181 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 16 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
