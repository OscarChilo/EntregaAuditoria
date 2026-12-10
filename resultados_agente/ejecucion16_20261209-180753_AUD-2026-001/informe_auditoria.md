# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 204 observaciones (ver `verificacion.md`).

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
| Conformes | 36 |
| Ítems con resultado N / O / M | 25 / 14 / 2 |
| Sin evidencia suficiente | 28 |
| Hallazgos redactados N / O / M | 25 / 17 / 2 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 §1 e historial de cambios demuestran la actualización del procedimiento de incidentes con el reglamento vigente. | SK-02 (O) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-18 §5 establece la regla de independencia, pero SIM-PIMS-12 §3 designa a la jefa de la OPDP como auditora líder y a un especialista de la OTI en el equipo, incumpliendo la regla establecida. | SK-02 (O) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 y su historial de cambios respaldan la actualización de la declaración de aplicabilidad con los 78 controles del Anexo A. | SK-02 (O) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.3 E4 | En SIM-PIMS-08 se observó que el procedimiento está en borrador. El requisito 4.3 E4 exige determinar los límites y la aplicabilidad del PIMS. | "SIM-PIMS-08 §3" [SIM-PIMS-08 §3] |
| HAL-2026-002 | N | 5.2 E4, E5 | En SIM-PIMS-02 e Historial de cambios se observó que se suprimió el compromiso de mejora continua. El requisito 5.2 E4, E5 exige que la alta dirección establezca una política de privacidad con contenidos mínimos y la difunda. | "Adecuación a ISO/IEC 27701:2025. Redacción simplificada de los compromisos." [SIM-PIMS-02 Historial de cambios] |
| HAL-2026-003 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que el plan de tratamiento se mantiene pendiente de aprobación formal. El requisito 6.1.3 E7 exige definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Estado Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05 Encabezado y §1] |
| HAL-2026-004 | N | 6.2 | En SIM-PIMS-06 se observó que no se evidencia plenamente un elemento metodológico. El requisito 6.2 exige establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "Objetivos de privacidad 2026 e indicadores [...] Código SIM-PIMS-06" [SIM-PIMS-06 Encabezado] |
| HAL-2026-005 | N | 7.5.2 E3 | En RG-09 se observó que documentos de evidencia se encuentran en borrador o pendientes de aprobación. El requisito 7.5.2 E3 exige asegurar identificación, formato y aprobación al crear o actualizar documentos. | "SIM-PIMS-05 / 3.1 / Presentado al CPSI; pendiente de aprobación / — / En revisión / 3.1 / 2025-06-16 / en borrador o pendiente; lista maestra: En revisión" [RG-09] |
| HAL-2026-006 | N | 8.3 E1 | En SIM-PIMS-05 se observó que el plan de tratamiento no ha sido aprobado formalmente. El requisito 8.3 E1 exige implementar el plan de tratamiento de riesgos de privacidad. | "Estado / Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05] |
| HAL-2026-007 | N | 9.1 | En SIM-PIMS-06 y SIM-PIMS-32 se observó falta de elementos detallados de seguimiento en ciertos puntos. El requisito 9.1 exige determinar qué, cómo y cuándo se mide y evaluar el desempeño del PIMS. | "Conservar los resultados del seguimiento y la medición del PIMS [...] Módulos Solicitudes ARCO-P y Capacitaciones" [SIM-PIMS-32 §1] |
| HAL-2026-008 | N | 9.2.1 | En SIM-PIMS-12 se observó la necesidad de consolidar evidencias de requisitos propios. El requisito 9.2.1 exige realizar auditorías internas a intervalos planificados. | "requisitos propios de la Universidad" [SIM-PIMS-12 §1] |
| HAL-2026-009 | N | 9.2.2 E6 (reabre HAL-2025-003) | En SIM-PIMS-12 §3 se observó falta de documentación asociada a la implementación del programa. El requisito 9.2.2 E6 exige planificar y mantener un programa de auditoría con contenidos mínimos. | "El informe de auditoría se presenta al CPSI y a los dueños de proceso" [SIM-PIMS-12 §7] |
| HAL-2026-010 | N | 9.3.2 E3 | En SIM-PIMS-13 §3 se observó la omisión de los cambios en expectativas de partes interesadas. El requisito 9.3.2 E3 exige que la revisión por la dirección incluya entradas mínimas. | "no conformidades y acciones correctivas: 3 no conformidades de 2026 por incidentes y revisiones" [SIM-PIMS-13 §3.3] |
| HAL-2026-011 | N | 10.2 | En SIM-PIMS-14 se observó que la verificación de eficacia de hallazgos anteriores se encuentra pendiente. El requisito 10.2 exige que, ante una no conformidad, se reaccione, analice causas, actúe y verifique la eficacia. | "Verificación de eficacia: Pendiente (AUD-2026-001)" [SIM-PIMS-14 §3] |
| HAL-2026-012 | N | A.1.2.3 | En SIM-PIMS-09 §2 se observó la necesidad de robustecer la trazabilidad documental de bases legales. El requisito A.1.2.3 exige determinar y documentar la base legal pertinente del tratamiento para las finalidades identificadas. | "RAT-01 Admisión · Responsable · Postulantes · Identificación, contacto, colegio de procedencia, notas del examen · Seleccionar a los ingresantes · Ejercicio de funciones públicas (Ley Universitaria)" [SIM-PIMS-09 §2] |
| HAL-2026-013 | N | A.1.2.5 E2 | En RG-01 se observó la existencia de consentimientos presenciales registrados por teléfono sin formulario firmado adjunto. El requisito A.1.2.5 E2 exige obtener y registrar el consentimiento según los procesos documentados. | "Excepciones: consentimientos vigentes sin evidencia del otorgamiento · C-017 · Salud y socioeconómicos · Consentimiento expreso por escrito · AV-03 v3.0 · 2026-03-11 · Presencial · — · Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-014 | N | A.1.2.6 E1 | En RG-04 se observó que el activo ACT-SRV-003 carece de evaluación de impacto. El requisito A.1.2.6 E1 exige evaluar la necesidad de una EIPD siempre que se planifique un tratamiento nuevo o un cambio. | "ACT-SRV-003 · Telepsicología (videoconsultas y fichas en línea) · Responsable · Jefa de la Unidad de Salud y Psicopedagogía · — · No figura · 2026-04-06" [RG-04] |
| HAL-2026-015 | N | A.1.2.7 E2, E3 | En SIM-PIMS-23 §2 se observó que el proveedor de aulas virtuales opera sin contrato firmado. El requisito A.1.2.7 E2, E3 exige tener un contrato escrito con cada encargado que utilice y asegurar que aborden los controles del Anexo A. | "ENC-02 · Proveedor B de aulas virtuales (simulado) · Plataforma de aulas virtuales · ACT-SRV-001 · 2025-02-03 · — · Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) · Sin contrato de encargo firmado · Extranjero" [SIM-PIMS-23 §2] |
| HAL-2026-016 | N | A.1.3.2 | En SIM-PIMS-10 §2 se observó la necesidad de evidenciar la total cobertura de obligaciones con titulares. El requisito A.1.3.2 exige determinar y documentar las obligaciones legales, regulatorias y de negocio con los titulares. | "Formulario público ARCO-P de la mesa de partes digital de la plataforma PIMS (no requiere cuenta)" [SIM-PIMS-10 §2] |
| HAL-2026-017 | N | A.1.3.4 | En SIM-PIMS-24 §1 se observó la necesidad de robustecer el registro de avisos. El requisito A.1.3.4 exige dar a los titulares información clara y fácilmente accesible que identifique al responsable y describa el tratamiento. | "Cada aviso se muestra en el momento de la recogida y queda publicado en el portal de transparencia." [SIM-PIMS-24 §1] |
| HAL-2026-018 | N | A.1.3.9 E1 | En RG-08 se observó que en solicitudes de acceso se informa qué datos se tratan pero no se entrega copia. El requisito A.1.3.9 E1 exige poder entregar al titular una copia de sus datos cuando la solicite. | "ARCO-2026-0003 · Acceso · Gestión de personal · 2026-01-16 · 2026-01-30 · 10 · Atendida en plazo... El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-019 | N | A.1.5.4 | En RG-07 se observó la correcta trazabilidad de operaciones de transferencia. El requisito A.1.5.4 exige registrar las transferencias hacia y desde terceros y cooperar con ellos para atender a los titulares. | "[RG-07] OP-001 a OP-012" [RG-07] |
| HAL-2026-020 | N | A.2.4.3 E2 | En SIM-PIMS-23 §4 se observó falta de evidencia sobre la disponibilidad pública de la política para el cliente. El requisito A.2.4.3 E2 exige poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "CNV-01 · Institución en convenio simulada 1 · 2019-03-01 · Instrucciones anexas al convenio (2019; actualizadas 2024) · Devolución resultados y borrar en 30 días · Ninguno" [SIM-PIMS-23 §4] |
| HAL-2026-021 | N | A.2.5.5 | En SIM-PIMS-17 §4 se observó el establecimiento de canales de notificación. El requisito A.2.5.5 exige notificar al cliente las solicitudes de divulgación jurídicamente vinculantes. | "Oficio y correo institucional" [SIM-PIMS-17 §4] |
| HAL-2026-022 | N | A.3.7 E2 | En SIM-PIMS-17 se observó que no se cubren integralmente todas las modalidades de transferencia. El requisito A.3.7 E2 exige tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | "Convenios en los que la UNSA es encargada (Centro de Idiomas)" [SIM-PIMS-23 §4] |
| HAL-2026-023 | N | A.3.10 | En SIM-PIMS-23 §5 se observó la exigencia general de contratos con proveedores. El requisito A.3.10 exige establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "Ningún proveedor accede a datos personales sin contrato de encargo firmado que incluya los controles del Anexo A aplicables" [SIM-PIMS-23 §5] |
| HAL-2026-024 | N | A.3.17 | En SIM-PIMS-07 se observó el desarrollo de programas formativos. El requisito A.3.17 exige dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | "Programa de capacitación y concienciación en privacidad... Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones" [SIM-PIMS-07 §1] |
| HAL-2026-025 | N | A.3.23 | En SIM-PIMS-05 §5 se observó la declaración del control de autenticación segura. El requisito A.3.23 exige implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | "Control: A.3.23 Autenticación segura / Sí / Riesgo R-01 / Sí" [SIM-PIMS-05 §5] |
| HAL-2026-026 | O | 7.2 E4 | En SIM-PIMS-07 §3 se observó que no se evalúa la eficacia de la capacitación, considerando suficiente la asistencia. El requisito 7.2 E4 exige determinar y asegurar la competencia del personal que influye en el desempeño de privacidad, incluyendo la evaluación de la eficacia. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-027 | O | 7.5.3 | En SIM-PIMS-08 y RG-09 se observó el uso de documentos en borrador o pendientes de aprobación formal. El requisito 7.5.3 exige controlar la información documentada para su disponibilidad y protección. | "SIM-PIMS-05 / 3.1 / Presentado al CPSI; pendiente de aprobación / — / En revisión / 3.1 / 2025-06-16 / en borrador o pendiente; lista maestra: En revisión" [RG-09] |
| HAL-2026-028 | O | 8.1 | En SIM-PIMS-08 y SIM-PIMS-23 se observó que existen documentos en borrador y contratos de encargados pendientes. El requisito 8.1 exige planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "SIM-PIMS-05 / 3.1 / Presentado al CPSI; pendiente de aprobación / — / En revisión / 3.1 / 2025-06-16 / en borrador o pendiente; lista maestra: En revisión" [RG-09] |
| HAL-2026-029 | O | 9.3.3 | En SIM-PIMS-13 §4 se observó la formalización de acuerdos de mejora. El requisito 9.3.3 exige que los resultados incluyan decisiones de mejora y cambios, documentados. | "AC-01 Asignar S/ 15 000 adicionales [...] AC-02 Priorizar la firma de adendas [...] AC-03 Evaluar el impacto del proyecto de modificación [...] AC-04 Mantener sin cambios el alcance" [SIM-PIMS-13 §4] |
| HAL-2026-030 | O | A.1.2.4 | En RG-01 se observó la existencia de consentimientos vigentes sin respaldo documental firmado. El requisito A.1.2.4 exige documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "Excepciones: consentimientos vigentes sin evidencia del otorgamiento · C-017 · Salud y socioeconómicos · Consentimiento expreso por escrito · AV-03 v3.0 · 2026-03-11 · Presencial · — · Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-031 | O | A.1.3.3 | En SIM-PIMS-24 §1 se observó la estructuración de avisos informativos. El requisito A.1.3.3 exige determinar y documentar qué información se entrega a los titulares y en qué momento. | "Cada aviso se muestra en el momento de la recogida y queda publicado en el portal de transparencia." [SIM-PIMS-24 §1] |
| HAL-2026-032 | O | A.1.3.5 E2 | En SIM-PIMS-10 §5 se observó la ausencia de un mecanismo específico para modificar el consentimiento. El requisito A.1.3.5 E2 exige ofrecer un mecanismo para modificar o retirar el consentimiento. | "Retiros de consentimiento · C-030 · Empleabilidad · 2025-05-05 · Retiro solicitado por el titular desde el portal" [RG-02] |
| HAL-2026-033 | O | A.1.4.2 E2 | En SIM-PIMS-05 §5 se observó la omisión de mecanismos específicos de limitación de recolección en la declaración. El requisito A.1.4.2 E2 exige limitar la recolección al mínimo relevante, proporcional y necesario. | "Se recogen solo los datos necesarios." [SIM-PIMS-02 §3] |
| HAL-2026-034 | O | A.1.4.3 E2 | En SIM-PIMS-05 §5 se observó que la declaración de aplicabilidad no detalla mecanismos para limitar el tratamiento. El requisito A.1.4.3 E2 exige limitar el tratamiento a lo adecuado, relevante y necesario. | "La Universidad Nacional de San Agustín de Arequipa trata datos personales de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes para cumplir su misión de formación, investigación y extensión." [SIM-PIMS-02 §1] |
| HAL-2026-035 | O | A.1.4.4 E2 | En SIM-PIMS-05 §5 se observó que no se documentan los aseguramientos de exactitud en todo el ciclo de vida. El requisito A.1.4.4 E2 exige asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-036 | O | A.1.4.6 | En RG-05 se observó que el activo ACT-INF-005 no tiene definido plazo ni método de eliminación. El requisito A.1.4.6 exige eliminar los datos o transformarlos de modo que no permitan identificar ni reidentificar a los titulares, tan pronto como dejen de ser necesarios. | "ACT-INF-005 · Base de egresados y bolsa de trabajo · — · —" [RG-05] |
| HAL-2026-037 | O | A.1.4.8 | En RG-05 se observó la ausencia de un plazo de conservación definido para el activo ACT-INF-005. El requisito A.1.4.8 exige no conservar los datos más tiempo del necesario para la finalidad. | "ACT-INF-005 · Base de egresados y bolsa de trabajo · — · —" [RG-05] |
| HAL-2026-038 | O | A.1.4.9 | En RG-05 se observó que el activo ACT-INF-005 carece de procedimiento de eliminación documentado. El requisito A.1.4.9 exige tener políticas, procedimientos o mecanismos documentados para la eliminación. | "ACT-INF-005 · Base de egresados y bolsa de trabajo · — · —" [RG-05] |
| HAL-2026-039 | O | A.1.4.10 E2 | En SIM-PIMS-05 §5 se observó la falta de documentación formal de controles de transmisión por redes. El requisito A.1.4.10 E2 exige aplicar controles a la transmisión por redes para que los datos lleguen a su destino previsto. | "Correo institucional con TLS" [SIM-PIMS-29 §3] |
| HAL-2026-040 | O | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 §1 se observó la correcta actualización del procedimiento de incidentes. El requisito DS016-2024 (seguimiento de HAL-2025-002) exige adecuar la gestión de incidentes al reglamento vigente. | "Actualización por el reglamento vigente (HAL-2025-002). Adecuación a ISO/IEC 27701:2025." [SIM-PIMS-11 §Historial de cambios] |
| HAL-2026-041 | O | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 §5 se observó la actualización de la declaración de aplicabilidad con los 78 controles. El requisito P-6.1.3.d (seguimiento de HAL-2025-E01) exige contar con la declaración de aplicabilidad alineada a la versión actual de la norma. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01)." [SIM-PIMS-05 §5] |
| HAL-2026-042 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En el plan de acción de HAL-2025-E02 se observó que la acción presenta un avance del 75% y se encuentra vencida sin cerrar. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige asegurar la implementación de mecanismos de cifrado y envío seguro de datos. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)." [core_auditactionplan] |
| HAL-2026-043 | M | 10.1 | En SIM-PIMS-13 §5 se observó que la eficacia del SGC fue calificada como parcial por la dirección. El requisito 10.1 exige mejorar continuamente la conveniencia, adecuación y eficacia del PIMS. | "La Universidad establece, implementa, mantiene y mejora continuamente el PIMS." [SIM-PIMS-01 §7] |
| HAL-2026-044 | M | A.3.16 | En SIM-PIMS-05 se observó seguimiento de riesgos pero no un programa específico de revisión de cumplimiento normativo en áreas. El requisito A.3.16 exige revisar con regularidad el cumplimiento de las políticas, reglas y normas de seguridad. | "La OPDP actualiza el avance de cada acción en el módulo de Riesgos de la plataforma PIMS y lo informa al CPSI cada trimestre." [SIM-PIMS-05 §7] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Establecer la aprobación y firma del documento SIM-PIMS-08 para asegurar la disponibilidad formal del alcance. | Jefa de la OPDP | 2027-01-19 | Verificar que el documento SIM-PIMS-08 cuente con aprobación formal y firmas registradas. |
| HAL-2026-002 | Actualizar el texto de SIM-PIMS-02 para reincorporar explícitamente el compromiso de mejora continua. | Jefa de la OPDP | 2027-01-19 | Comprobar que la versión vigente de la política de privacidad incluya todos los compromisos mínimos exigidos por la norma. |
| HAL-2026-003 | Conseguir la aprobación formal y la firma de los dueños de riesgo en la próxima sesión del CPSI. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar el acta de aprobación del plan de tratamiento y la firma de los dueños de riesgo. |
| HAL-2026-004 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Revisar que todos los elementos de planificación de objetivos cuenten con soporte documental verificable. |
| HAL-2026-005 | Ejecutar la revisión final y aprobación por parte de las autoridades competentes de los documentos observados. | Jefa de la OPDP | 2027-01-19 | Comprobar en la lista maestra que los documentos se encuentran en estado vigente y con aprobación formal. |
| HAL-2026-006 | Formalizar la aprobación del plan de tratamiento de riesgos en el CPSI. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar la resolución o acta de aprobación del plan de tratamiento de riesgos. |
| HAL-2026-007 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Validar que la medición de desempeño contenga todos los registros obligatorios de seguimiento. |
| HAL-2026-008 | Causa por determinar con el dueño del proceso | Jefa de la Oficina de Gestión de la Calidad | 2027-01-19 | Comprobar que las listas de verificación de la auditoría incluyan los requisitos propios de la organización. |
| HAL-2026-009 | Actualizar el expediente del programa de auditoría con los registros formales de cumplimiento. | Jefa de la Oficina de Gestión de la Calidad | 2027-01-19 | Verificar que el expediente del programa de auditoría contenga todos los registros de ejecución e informes previos. |
| HAL-2026-010 | Actualizar la plantilla de entradas para la revisión por la dirección para contemplar los cambios en las necesidades de las partes interesadas. | Secretaría del CPSI | 2027-01-19 | Revisar la siguiente acta de revisión por la dirección para asegurar la inclusión de esta entrada obligatoria. |
| HAL-2026-011 | Programar y realizar la revisión formal de la eficacia de las acciones de los hallazgos anteriores en el marco de AUD-2026-001. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar los registros de cierre de eficacia en el sistema de gestión para los hallazgos en seguimiento. |
| HAL-2026-012 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Verificar que el registro de actividades mantenga la correspondencia exacta con las bases legales aplicables. |
| HAL-2026-013 | Implementar un mecanismo de validación para impedir el registro de consentimientos escritos sin la constancia digitalizada o física firmada. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar mediante una nueva consulta a la base de datos que los registros observados cuenten con el documento firmado adjunto. |
| HAL-2026-014 | Elaborar y aprobar la evaluación de impacto en la privacidad (EIPD) para el activo ACT-SRV-003. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar la aprobación formal de la EIPD y su registro en la plataforma PIMS para el activo de telepsicología. |
| HAL-2026-015 | Concluir la revisión legal y formalizar la firma del contrato de encargo con el proveedor de la plataforma de aulas virtuales dentro del plazo establecido. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la existencia del contrato de encargo firmado que incluya los controles del Anexo A. |
| HAL-2026-016 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Revisar que la documentación de canales de atención refleje todas las obligaciones vigentes. |
| HAL-2026-017 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Comprobar la accesibilidad pública de los avisos de privacidad actualizados. |
| HAL-2026-018 | Modificar el protocolo de respuesta a solicitudes de acceso para asegurar la entrega efectiva de una copia de los datos personales requeridos. | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2027-01-19 | Verificar en los registros de solicitudes de acceso futuras que se adjunte o entregue la copia solicitada. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Revisar periódicamente el registro de transferencias para garantizar su exactitud. |
| HAL-2026-020 | Adjuntar formalmente la política de tratamiento y disposición segura a los convenios y anexos vigentes con las instituciones clientes. | Director del Centro de Idiomas | 2027-01-19 | Verificar que las instituciones en convenio cuenten con acceso documentado a la política de disposición de datos. |
| HAL-2026-021 | Causa por determinar con el dueño del proceso | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Comprobar los registros de comunicación formal ante solicitudes de divulgación jurídicamente vinculantes. |
| HAL-2026-022 | Actualizar el documento SIM-PIMS-17 para incluir directrices integrales sobre las transferencias internas y externas de datos personales. | Jefa de la OPDP | 2027-01-19 | Verificar que la normativa interna regule de forma expresa todas las vías de transferencia de datos. |
| HAL-2026-023 | Causa por determinar con el dueño del proceso | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Revisar la carpeta de contratos para confirmar la inclusión de estipulaciones de seguridad en cada relación. |
| HAL-2026-024 | Causa por determinar con el dueño del proceso | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Verificar los porcentajes de asistencia y cumplimiento de las metas de capacitación anuales. |
| HAL-2026-025 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Comprobar la operatividad y obligatoriedad del doble factor de autenticación en los sistemas críticos. |
| HAL-2026-026 | Establecer evaluaciones de conocimientos o desempeño posterior en el programa de capacitación para el siguiente periodo. | Jefe de la Unidad de Recursos Humanos | 2027-02-18 | Verificar que los registros de capacitación incluyan evaluaciones de eficacia y no solo listas de asistencia. |
| HAL-2026-027 | Actualizar los estados en el gestor documental y finalizar el proceso de aprobación de los documentos observados. | Jefa de la OPDP | 2027-02-18 | Verificar en la lista maestra que todos los documentos de uso oficial se encuentren en estado vigente. |
| HAL-2026-028 | Completar la firma de los contratos de encargados pendientes y formalizar la aprobación de la documentación del SGC. | Jefa de la OPDP | 2027-02-18 | Verificar la resolución de los pendientes documentales y contractuales en el seguimiento de gestión. |
| HAL-2026-029 | Causa por determinar con el dueño del proceso | Secretaría del CPSI | 2027-02-18 | Comprobar el avance y cumplimiento de los acuerdos consignados en el acta de revisión por la dirección. |
| HAL-2026-030 | Revisar los procedimientos de captura de consentimiento presencial para garantizar el registro obligatorio de la evidencia documental. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-02-18 | Verificar que la totalidad de los consentimientos vigentes posean la evidencia digital o física correspondiente. |
| HAL-2026-031 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-02-18 | Revisar la correspondencia entre los avisos publicados y las actividades de tratamiento vigentes. |
| HAL-2026-032 | Actualizar el procedimiento SIM-PIMS-10 y la plataforma digital para habilitar la funcionalidad de modificación de alcances del consentimiento. | Jefa de la OPDP | 2027-02-18 | Verificar la implementación técnica y documental del mecanismo de modificación de consentimientos. |
| HAL-2026-033 | Actualizar el documento SIM-PIMS-05 para documentar los mecanismos concretos de limitación en la recogida de datos. | Jefa de la OPDP | 2027-02-18 | Comprobar que la declaración de aplicabilidad contemple expresamente las medidas de minimización de datos. |
| HAL-2026-034 | Actualizar el cuadro de la declaración de aplicabilidad para reflejar los mecanismos de limitación del tratamiento. | Jefa de la OPDP | 2027-02-18 | Verificar la inclusión de los controles de limitación del tratamiento en la documentación del SGC. |
| HAL-2026-035 | Desarrollar y documentar los controles aplicables al mantenimiento de la exactitud de los datos en SIM-PIMS-05. | Jefa de la OPDP | 2027-02-18 | Validar que la documentación del SGC detalle los procesos de verificación de exactitud de la información. |
| HAL-2026-036 | Actualizar los registros de inventario de activos y la tabla de conservación (SIM-PIMS-26) asignando los criterios de supresión para la base de egresados. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar en el registro de activos RG-05 que el activo ACT-INF-005 cuente con plazos y métodos definidos. |
| HAL-2026-037 | Determinar y documentar el plazo de conservación aplicable a ACT-INF-005 en coordinación con la OPDP. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Comprobar que el registro de activos refleje el plazo de conservación formalmente aprobado para la bolsa de trabajo. |
| HAL-2026-038 | Incorporar en la tabla de conservación el procedimiento seguro de eliminación de los registros de la bolsa de trabajo. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar la existencia de un mecanismo de eliminación documentado y aplicable al activo observado. |
| HAL-2026-039 | Actualizar la declaración de aplicabilidad (SIM-PIMS-05) para documentar formalmente los mecanismos de cifrado y protección en redes. | Jefe de la OTI | 2027-02-18 | Verificar que la documentación formal de aplicabilidad incorpore los controles de transmisión de datos. |
| HAL-2026-040 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-02-18 | Verificar la correcta aplicación de los plazos y criterios del reglamento vigente en la gestión de incidentes. |
| HAL-2026-041 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-02-18 | Verificar que la declaración de aplicabilidad mantenga los 78 controles vigentes debidamente gestionados. |
| HAL-2026-042 | Completar el 25% restante de las actividades pendientes para el cierre definitivo de la acción correctiva del hallazgo HAL-2025-E02. | Jefe de la OTI | 2027-02-18 | Verificar la implementación técnica de los mecanismos de cifrado y el cierre formal del plan de acción en el sistema. |
| HAL-2026-043 | Dar seguimiento estricto a la ejecución de los planes de acción vinculados a los objetivos en riesgo (OBJ-2 a OBJ-4). | Oficina de Protección de Datos Personales (OPDP) | 2027-03-20 | Comprobar en la siguiente revisión por la dirección una mejora en la valoración de la eficacia global del PIMS. |
| HAL-2026-044 | Establecer un cronograma de inspecciones o revisiones de cumplimiento de políticas de seguridad y privacidad a nivel de las dependencias. | Oficina de Protección de Datos Personales (OPDP) | 2027-03-20 | Verificar la realización de las revisiones periódicas de cumplimiento conforme al programa establecido. |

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

Se auditó el Sistema de Gestión de Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa (AUD-2026-001) con el objetivo de verificar su conformidad frente a la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, mediante revisión documental y pruebas sobre registros de la base de datos (corte 2026-10-15). Sobre un total de 108 requisitos verificados, se determinaron 36 conformidades, 25 no conformidades mayores, 14 no conformidades menores, 2 oportunidades de mejora y 28 requisitos sin evidencia. Los temas más críticos identificados corresponden a la falta de aprobación formal en planes de tratamiento y procedimientos clave, brechas en la documentación de obligaciones y consentimientos de los titulares, y la presencia de un volumen significativo de requisitos que no presentaron evidencia documental para su evaluación.

## Conclusiones

- **Conformidad general con los criterios:** Según la evidencia documental revisada, el PIMS de la institución no cumple cabalmente con todos los criterios de la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, evidenciando debilidades significativas en la formalización de procesos y controles. Esto se fundamenta en la existencia de 25 no conformidades mayores (como HAL-2026-003 sobre el plan de tratamiento pendiente de aprobación y HAL-2026-005 sobre documentos en borrador o pendientes de aprobación).
- **Implementación y mantenimiento del PIMS:** El PIMS se encuentra implementado de manera parcial, pero no se mantiene eficazmente en su totalidad debido a deficiencias en la gestión de riesgos, el control de la información documentada y la falta de eficacia en el cierre de hallazgos de auditorías anteriores. Esto se sustenta en el incumplimiento de requisitos normativos esenciales, tales como la revisión por la dirección (HAL-2026-010) y la verificación de eficacia de hallazgos previos (HAL-2026-011, que reabre hallazgos no eficaces de periodos anteriores).

## Limitaciones

- Se identificaron 28 requisitos sin evidencia documental aportada para su evaluación (A.1.4.5, A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.4.4, A.2.5.2, A.2.5.6, A.2.5.7, A.2.5.8, A.2.5.9, A.3.5, A.3.6, A.3.8, A.3.9, A.3.18, A.3.19, A.3.20, A.3.21, A.3.22, A.3.24, A.3.25, A.3.26, A.3.27, A.3.28, A.3.29, A.3.30, A.3.31).
- La auditoría se basó exclusivamente en la revisión documental y pruebas sobre registros de la base de datos con corte al 2026-10-15; no se realizaron entrevistas al personal ni muestreo o verificaciones físicas en campo.
- Los resultados, hallazgos y conclusiones contenidos en este informe fueron propuestos por un agente de inteligencia artificial (AEA-PIMS) con base en las evidencias y parámetros provistos, por lo que deben ser revisados, validados y aprobados formalmente por el equipo auditor interno de la organización.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 204 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 17 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
