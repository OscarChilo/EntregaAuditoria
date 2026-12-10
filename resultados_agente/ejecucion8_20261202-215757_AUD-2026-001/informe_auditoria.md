# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 90 observaciones (ver `verificacion.md`).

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
- **Alcance:** Procesos del alcance del PIMS (SIM-PIMS-01 v3.1): admisión, matrícula y registro académico, bienestar universitario, gestión de personal, gestión de la investigación, bolsa de trabajo y seguimiento de egresados, y exámenes del Centro de Idiomas para instituciones en convenio (rol de encargado); revisión documental
- **Criterios:** Cláusulas 4 a 10 y controles del Anexo A de ISO/IEC 27701:2025 (los 78 controles); política SIM-PIMS-02

## 2. Metodología

Revisión documental de las evidencias entregadas, con apoyo del agente de IA (skills SK-02 a SK-04, modelo de Gemini). El agente propuso los resultados; el equipo auditor los revisa. Además: seguimiento de los hallazgos anteriores registrados en la BD-PIMS-UNSA y comparación de cada documento con su versión anterior.

## 3. Resumen de resultados

| Resultado | Cantidad |
|---|---|
| Requisitos verificados | 108 |
| Conformes | 36 |
| Ítems con resultado N / O / M | 10 / 20 / 2 |
| Sin evidencia suficiente | 40 |
| Hallazgos redactados N / O / M | 11 / 20 / 2 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 2 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 v3.1 muestra la actualización por el reglamento vigente y SIM-PIMS-14 §3 registra la acción como cerrada y ejecutada. | SK-02 (N) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-12 §3 asigna como auditor líder a la jefa de la OPDP y como equipo a personal de la OPDP y OTI, manteniendo la dependencia señalada en el hallazgo anterior. | SK-02 (O) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 e historial de cambios demuestran que se elaboró la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025. | SK-02 (N) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 6.1.1 | En SIM-PIMS-05 se observó que el plan de tratamiento de los riesgos de privacidad carece de la evidencia verificable completa de algunos elementos. El requisito 6.1.1 exige Determinar riesgos y oportunidades (a partir de 4.1 y 4.2) y planificar acciones para abordarlos. | "El plan de tratamiento de los riesgos de privacidad del periodo 2026, los controles seleccionados y la declaración de aplicabilidad" [SIM-PIMS-05 §1] |
| HAL-2026-002 | N | 6.1.3 E5, E7 | En SIM-PIMS-05 se observó que la declaración de aplicabilidad remite a la plataforma y el plan de tratamiento está pendiente de firma. El requisito 6.1.3 E5, E7 exige Definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01)." [SIM-PIMS-05 §5] |
| HAL-2026-003 | N | 6.2 | En SIM-PIMS-06 se observó que la definición de los objetivos no detalla completamente la evidencia de algunos elementos formales. El requisito 6.2 exige Establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "Qué se hará / Recursos / Responsable / Plazo [...] Implementar la mesa de partes digital ARCO-P en la plataforma PIMS / 1 analista de la OPDP / Jefa de la OPDP / 2026-06-30" [SIM-PIMS-06 §2] |
| HAL-2026-004 | N | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que el programa de auditoría requiere documentar formalmente todos los apartados exigidos. El requisito 9.2.2 exige Planificar y mantener un programa de auditoría con contenidos mínimos. | "Frecuencia, objetivos, alcance, criterios, agenda, auditados y lista de verificación" [SIM-PIMS-12 §6] |
| HAL-2026-005 | N | 10.2 E6 | En SIM-PIMS-09 se observó que el registro de actividades no documenta explícitamente la base legal detallada en todos los puntos específicos del control. El requisito A.1.2.3 exige Determinar y documentar la base legal pertinente del tratamiento para las finalidades identificadas, y poder demostrar su cumplimiento. | "Base legal: Ejercicio de funciones públicas (Ley Universitaria)" [SIM-PIMS-09 §2] |
| HAL-2026-006 | N | A.1.2.3 | En SIM-PIMS-05 se observó que el contrato con el encargado del servicio de aulas virtuales se encuentra pendiente de suscripción formal. El requisito A.1.2.7 E2, E3 exige Tener un contrato escrito con cada encargado que utilice y asegurar que esos contratos aborden la implementación de los controles apropiados del Anexo A (ver Tabla A.2). | SIM-PIMS-05 §3 no menciona la suscripción formal completada del contrato de aulas virtuales. |
| HAL-2026-007 | N | A.1.2.7 E2, E3 | En SIM-PIMS-05 y SIM-PIMS-08 se observó que no se cuenta con un procedimiento específico para la eliminación segura de datos de la bolsa de trabajo. El requisito A.1.4.6 E2 exige Eliminar los datos o transformarlos de modo que no permitan identificar ni reidentificar a los titulares, tan pronto como dejen de ser necesarios para las finalidades identificadas. | SIM-PIMS-08 no menciona un procedimiento documentado y aprobado para la eliminación de la bolsa de trabajo. |
| HAL-2026-008 | N | A.1.4.6 E2 | En SIM-PIMS-08 se observó que el procedimiento general se encuentra en estado de borrador y sin aprobación formal. El requisito A.1.4.9 E2 exige Tener políticas, procedimientos o mecanismos documentados para la eliminación. | SIM-PIMS-08 §1 no presenta firma de aprobación y figura como borrador. |
| HAL-2026-009 | N | A.1.4.9 E2 | En SIM-PIMS-02 y SIM-PIMS-05 se observó que los acuerdos de seguridad con proveedores no detallan todos los elementos normativos requeridos. El requisito A.3.10 exige Establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "Se entrega a los proveedores que tratan datos por encargo, junto con su contrato." [SIM-PIMS-02 §7] |
| HAL-2026-010 | N | A.3.10 | En SIM-PIMS-01 se observó que el análisis de contexto no incluye la evaluación del cambio climático u otras cuestiones emergentes similares. El requisito 4.1 E2 exige Determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización en el tratamiento. | SIM-PIMS-01 §2 no menciona el cambio climático. |
| HAL-2026-011 | N | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En el plan de acción de seguimiento se observó que la actividad correctiva correspondiente al HAL-2025-E02 se encuentra vencida y sin concluir. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige Verificación de HAL-2025-E02: Se envían listas de notas con datos personales por correo sin cifrar. | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). |
| HAL-2026-012 | O | 4.1 E2 | En SIM-PIMS-02 se observó que la política de privacidad no explicita el compromiso con la mejora continua. El requisito 5.1 E7 exige La alta dirección demuestra liderazgo y compromiso con el PIMS. | SIM-PIMS-02 §4 no incluye explícitamente el compromiso de promover la mejora continua. |
| HAL-2026-013 | O | 5.1 E7 | En SIM-PIMS-02 se observó que la política no contempla de forma expresa el compromiso de mejora continua del sistema. El requisito 5.2 E4 exige La alta dirección establece una política de privacidad con contenidos mínimos y la difunde. | SIM-PIMS-02 §4 no contempla el compromiso de mejora continua dentro de los compromisos de la política. |
| HAL-2026-014 | O | 5.2 E4 | En SIM-PIMS-07 se observó que no se realizan evaluaciones de eficacia posteriores a las capacitaciones del personal. El requisito 7.2 E4 exige Determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-015 | O | 7.2 E4 | En SIM-PIMS-05 se observó que el control sobre los proveedores en la nube externos se encuentra en ejecución parcial. El requisito 8.1 exige Planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "Contratos con encargados / Uso de proveedores en la nube (R-03) / Parcial" [SIM-PIMS-05 §5] |
| HAL-2026-016 | O | 8.1 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos global se encuentra presentado pero pendiente de aprobación formal. El requisito 8.3 exige Implementar el plan de tratamiento de riesgos de privacidad. | "El plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-017 | O | 8.3 | En SIM-PIMS-10 se observó que no se detalla el procedimiento operativo específico para notificar a terceros sobre modificaciones de datos. El requisito A.1.3.8 E2 exige Informar a los terceros con quienes se compartieron datos sobre cualquier modificación, retiro u oposición relativa a esos datos, e implementar políticas, procedimientos o mecanismos apropiados para hacerlo. | SIM-PIMS-10 §6 no describe un mecanismo operativo detallado para la comunicación escrita a terceros. |
| HAL-2026-018 | O | 9.3.2 E3 | En SIM-PIMS-05 se observó que falta definir un criterio general de minimización aplicable de forma transversal. El requisito A.1.4.2 exige Limitar la recolección al mínimo relevante, proporcional y necesario. | SIM-PIMS-05 §3 menciona acciones puntuales en Admisión pero no un criterio transversal general documentado. |
| HAL-2026-019 | O | A.1.3.8 E2 | En SIM-PIMS-05 se observó ausencia de mecanismos generales documentados para limitar el tratamiento en todos los procesos. El requisito A.1.4.3 exige Limitar el tratamiento a lo adecuado, relevante y necesario. | SIM-PIMS-05 §3 detalla mitigaciones solo para Admisión sin extender mecanismos generales al resto de procesos. |
| HAL-2026-020 | O | A.1.4.2 | En SIM-PIMS-02 se observó que no se detalla el aseguramiento de la exactitud de los datos a lo largo de todo su ciclo de vida. El requisito A.1.4.4 E2 exige Asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "Los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-021 | O | A.1.4.3 | En SIM-PIMS-05 se observó que la bolsa de trabajo mantiene un plazo de conservación indefinido. El requisito A.1.4.8 exige No conservar los datos más tiempo del necesario para la finalidad. | "Conservación indefinida de datos de la bolsa de trabajo" [SIM-PIMS-05 §3] |
| HAL-2026-022 | O | A.1.4.4 E2 | En SIM-PIMS-05 se identificaron envíos previos de listas de notas sin cifrar a través del correo electrónico. El requisito A.1.4.10 exige Aplicar controles a la transmisión por redes para que los datos lleguen a su destino previsto. | "Envío de listas de notas por correo sin cifrar" [SIM-PIMS-05 §3] |
| HAL-2026-023 | O | A.1.4.8 | En SIM-PIMS-09 se observó que las transferencias internacionales se mencionan genéricamente sin especificar los países de destino. El requisito A.1.5.3 exige Especificar y documentar los países y organismos internacionales a los que pueden transferirse los datos. | "servidores del proveedor en el extranjero" [SIM-PIMS-09 §2] |
| HAL-2026-024 | O | A.1.4.10 | En SIM-PIMS-09 se observó que no se adjuntan las instrucciones documentadas específicas del cliente para el rol de encargado. El requisito A.2.2.3 E1 exige Los datos del cliente se tratan solo para las finalidades de sus instrucciones documentadas. | SIM-PIMS-09 §2 no adjunta el documento físico o digital que contenga las instrucciones específicas de la institución cliente. |
| HAL-2026-025 | O | A.1.5.3 | En SIM-PIMS-05 se observó que no existen reglas integrales que cubran todas las modalidades de transferencia de datos. El requisito A.3.7 E2 exige Tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | SIM-PIMS-05 §3 aborda riesgos de transmisión específicos pero carece de un procedimiento integral unificado. |
| HAL-2026-026 | O | A.2.2.3 E1 | En SIM-PIMS-05 se observó que el requisito de autenticación segura carece de un procedimiento completo asociado. El requisito A.3.23 E2 exige Implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | "A.3.23 Autenticación segura (doble factor)" [SIM-PIMS-05 §3] |
| HAL-2026-027 | O | A.3.7 E2 | En SIM-PIMS-08 se observó que no se documentan pruebas regulares de las copias de seguridad realizadas. El requisito A.3.24 E2 exige Mantener y probar con regularidad copias de seguridad de los datos y sistemas. | "copia de seguridad diaria" [SIM-PIMS-08 §4] |
| HAL-2026-028 | O | A.3.23 E2 | En SIM-PIMS-08 se observó que no se evidencia el análisis periódico de los registros de actividad y excepciones. El requisito A.3.25 E3 exige Generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | "bitácora de seguridad de la plataforma" [SIM-PIMS-08 §4] |
| HAL-2026-029 | O | A.3.24 E2 | En SIM-PIMS-05 se observó que no se detallan las reglas específicas de criptografía ni la gestión de claves. El requisito A.3.26 E2, E3 exige Definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "A.3.26 Criptografía" [SIM-PIMS-05 §3] |
| HAL-2026-030 | O | A.3.25 E3 | En SIM-PIMS-05 se observó que la base para transferencias internacionales presenta un estado de implementación parcial. El requisito A.1.5.2 exige Identificar y documentar la base para transferencias entre jurisdicciones. | "El proveedor de aulas virtuales aloja datos fuera del país" [SIM-PIMS-05 §5] |
| HAL-2026-031 | O | A.3.26 E2, E3 | En SIM-PIMS-05 se observó que falta un mecanismo formal que revise de manera integral el cumplimiento de las normas de seguridad. El requisito A.3.16 exige Revisar con regularidad el cumplimiento de las políticas, reglas y normas de seguridad. | "La OPDP actualiza el avance de cada acción en el módulo de Riesgos de la plataforma PIMS y lo informado al CPSI cada trimestre." [SIM-PIMS-05 §7] |
| HAL-2026-032 | M | A.1.5.2 | En SIM-PIMS-14 se observó que la acción correctiva del hallazgo previo HAL-2025-002 fue implementada satisfactoriamente. El requisito DS016-2024 (seguimiento de HAL-2025-002) exige Verificación de HAL-2025-002 (O, AUD-2025-001, requisito DS016-2024 de Ley N.° 29733): El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. | "El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. / Actualizar el procedimiento de incidentes con los criterios, plazos y responsables de notificación del reglamento vigente. / Jefa de la OPDP / 2026-03-31 / Cerrada (2026-03-20) / Pendiente (AUD-2026-001)" [SIM-PIMS-14 §3] |
| HAL-2026-033 | M | A.3.16 | En SIM-PIMS-05 se observó que la declaración de aplicabilidad fue actualizada con los controles de la nueva norma (atendiendo HAL-2025-E01). El requisito P-6.1.3.d (seguimiento de HAL-2025-E01) exige Verificación de HAL-2025-E01 (O, AUD-2025-002, requisito P-6.1.3.d de ISO/IEC 27701:2025): No hay plan de transition a ISO/IEC 27701:2025; la declaración de aplicabilidad conserva los controles de 2019. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01)." [SIM-PIMS-05 §5] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en la siguiente auditoría que el plan contenga todos los elementos con evidencia verificable. |
| HAL-2026-002 | Causa por determinar con el dueño del proceso | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar que el plan de tratamiento cuente con las firmas y la declaración completa aprobada. |
| HAL-2026-003 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Revisar que el documento de objetivos incluya de forma explícita todos los elementos requeridos. |
| HAL-2026-004 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Verificar que los futuros programas de auditoría incluyan explícitamente todos los contenidos mínimos. |
| HAL-2026-005 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-01-19 | Comprobar que el registro de actividades vincule claramente la base legal a cada finalidad. |
| HAL-2026-006 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la existencia del contrato firmado con el proveedor en el registro de Asesoría Jurídica. |
| HAL-2026-007 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-01-19 | Comprobar la eliminación efectiva de los registros que hayan cumplido su plazo de conservación. |
| HAL-2026-008 | Causa por determinar con el dueño del proceso | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar que el documento cuente con estado vigente y firmas aprobadas en el sistema. |
| HAL-2026-009 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar que los contratos incluyan los requerimientos específicos de seguridad de la información. |
| HAL-2026-010 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar que el documento de contexto incluya la revisión de cuestiones externas ampliadas. |
| HAL-2026-011 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Verificar la conclusión de la medida de seguridad pendiente de implementación. |
| HAL-2026-012 | Causa por determinar con el dueño del proceso | Consejo Universitario | 2027-02-18 | Verificar que la versión vigente de la política contenga el enunciado del compromiso de mejora continua. |
| HAL-2026-013 | Causa por determinar con el dueño del proceso | Consejo Universitario | 2027-02-18 | Revisar que la política formalizada incluya todos los aspectos normativos exigidos. |
| HAL-2026-014 | Causa por determinar con el dueño del proceso | Unidad de Recursos Humanos | 2027-02-18 | Verificar que se registren los resultados de las evaluaciones de eficacia en el módulo de capacitaciones. |
| HAL-2026-015 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Comprobar que el estado de implementación de los proveedores externos refleje un cumplimiento total. |
| HAL-2026-016 | Causa por determinar con el dueño del proceso | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-02-18 | Verificar la aprobación formal y el registro del plan de tratamiento en el sistema PIMS. |
| HAL-2026-017 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la existencia del procedimiento documentado para la notificación a terceros. |
| HAL-2026-018 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la inclusión de directrices de minimización en las guías operativas de las unidades. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la aplicación de controles de limitación en las revisiones periódicas de los procesos. |
| HAL-2026-020 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar que los procedimientos incluyan pautas claras de mantenimiento de la calidad de los datos. |
| HAL-2026-021 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar la actualización del registro de tratamientos con plazos de conservación definidos para la bolsa de trabajo. |
| HAL-2026-022 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Verificar la implementación de controles técnicos de cifrado en la transmisión de correos institucionales. |
| HAL-2026-023 | Causa por determinar con el dueño del proceso | Jefa de la OPDP | 2027-02-18 | Revisar que RAT-05 detalle correctamente los países de destino de las transferencias internacionales. |
| HAL-2026-024 | Causa por determinar con el dueño del proceso | Jefe del Centro de Idiomas | 2027-02-18 | Verificar la disponibilidad de las instrucciones documentadas del cliente asociadas al RAT-07. |
| HAL-2026-025 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la publicación y difusión de la normativa de transferencias de información. |
| HAL-2026-026 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Verificar la existencia del manual o procedimiento técnico de autenticación segura aprobado. |
| HAL-2026-027 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Comprobar la existencia de actas o registros de pruebas de restauración exitosas. |
| HAL-2026-028 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Verificar la existencia de reportes periódicos de revisión de registros de actividad. |
| HAL-2026-029 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Comprobar la disponibilidad del documento de normas criptográficas aprobado. |
| HAL-2026-030 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Verificar que el estado de implementación de la base de transferencia figure como concluido. |
| HAL-2026-031 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la emisión de informes de revisión de cumplimiento de normativas de seguridad. |
| HAL-2026-032 | Ninguna requerida por encontrarse cerrada. | Jefa de la OPDP | 2027-03-20 | Verificado documentalmente en SIM-PIMS-11 v3.1. |
| HAL-2026-033 | Ninguna requerida por encontrarse cerrada. | Jefa de la OPDP | 2027-03-20 | Verificado en la matriz de brecha y en SIM-PIMS-05. |

## 7. Cambios respecto de la versión anterior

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

## 8. Resumen ejecutivo, conclusiones y limitaciones (redactados por SK-04)

## Resumen ejecutivo

Durante la auditoría interna AUD-2026-001 se verificó la conformidad del Sistema de Gestión de Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa frente a los criterios establecidos en las cláusulas 4 a 10 y los 78 controles del Anexo A de la norma ISO/IEC 27701:2025, abarcando los procesos definidos en el alcance (SIM-PIMS-01 v3.1) mediante una revisión documental. Se evaluaron un total de 106 requisitos, obteniendo 36 conformidades, 9 no conformidades (N), 19 oportunidades de mejora (O), 2 observaciones de menor relevancia (M) y 40 requisitos sin evidencia. Los temas más críticos identificados corresponden a deficiencias en la gestión y tratamiento formal de riesgos de privacidad, la falta de aprobación de planes clave y la ausencia de evidencia documental en numerosos controles del Anexo A.

## Conclusiones

- **Conformidad parcial con los criterios de auditoría:** De acuerdo con la revisión documental realizada, el PIMS no cumple plenamente con todos los criterios de las cláusulas 4 a 10 y del Anexo A de la norma ISO/IEC 27701:2025, evidenciándose 9 no conformidades que afectan elementos normativos esenciales (como se observa en HAL-2026-001, HAL-2026-002 y HAL-2026-003).
- **Implementación y mantenimiento eficaz no demostrados:** No se puede concluir que el sistema se mantenga eficazmente en su totalidad, debido a la presencia de hallazgos recurrentes de auditorías anteriores que continúan abiertos o insatisfactorios (tales como HAL-2026-004 que reabre el HAL-2025-003, HAL-2026-010 que da seguimiento a HAL-2025-002, HAL-2026-011 respecto a HAL-2025-E01, y HAL-2026-031 sobre HAL-2025-E02).
- **Deficiencias en la formalización documental y operativa:** Se constató la falta de aprobación y suscripción formal en instrumentos clave para el sistema, tales como planes de tratamiento de riesgos, declaraciones de aplicabilidad y contratos con encargados (evidenciado en HAL-2026-002 y HAL-2026-006).

## Limitaciones

- Se identificó un alto número de requisitos sin evidencia documental aportada (40 requisitos, entre ellos A.1.2.4, A.1.2.5, A.2.2.2, A.3.5, entre otros).
- La presente auditoría se ejecutó exclusivamente mediante revisión documental, por lo que no se realizaron entrevistas al personal ni muestreo o verificación en campo.
- Los resultados, análisis y conclusiones presentados han sido propuestos por un Agente de Inteligencia Artificial (AEA-PIMS) y constituyen una propuesta preliminar que requiere la revisión, validación y decisión final por parte del equipo auditor interno de la organización.

## 9. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.5.0; skills SK-02 v0.3, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 14 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`). El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 90 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 14 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 10. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
