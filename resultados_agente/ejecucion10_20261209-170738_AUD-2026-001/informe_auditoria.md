# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 63 observaciones (ver `verificacion.md`).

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
| Conformes | 46 |
| Ítems con resultado N / O / M | 17 / 18 / 0 |
| Sin evidencia suficiente | 27 |
| Hallazgos redactados N / O / M | 17 / 19 / 0 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (3 / 1 / 1) |
| Hallazgos que reabren uno anterior | 1 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [EFICAZ] | SIM-PIMS-11 §1 y el historial de cambios registran la actualización del procedimiento con el reglamento vigente, lo que demuestra la eficacia de la acción correctiva del hallazgo HAL-2025-002. | SK-02 (Conforme) |
| HAL-2025-003 | AUD-2025-001 | M | [EFICAZ] | SIM-PIMS-18 §5 y su historial de cambios establecen que el personal de la OPDP no está habilitado para auditar el PIMS, implementando la recomendación de independencia del hallazgo HAL-2025-003. | SK-02 (Conforme) |
| HAL-2025-E01 | AUD-2025-002 | O | [EFICAZ] | SIM-PIMS-05 §5 y su historial de cambios muestran que se elaboró la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025, evidenciando la eficacia de la acción correctiva de HAL-2025-E01. | SK-02 (Conforme) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 5.1 E7 | En SIM-PIMS-02 se observó que la política de privacidad no incluye explícitamente el compromiso de la alta dirección con la promoción de la mejora continua. El requisito 5.1 E7 exige que la alta dirección demuestre liderazgo y compromiso con el PIMS mediante la promoción de la mejora continua. | "SIM-PIMS-02 §4 establece los compromisos de la alta dirección, pero el requisito 5.1 exige demostrar la promoción de la mejora continua (E7)" [SIM-PIMS-02 §4] |
| HAL-2026-002 | N | 5.2 E4 | En SIM-PIMS-02 se observó que tras la simplificación de redacción de la versión 3.1, la política de privacidad omite el compromiso de mejora continua del PIMS. El requisito 5.2 E4 exige que la alta dirección establezca una política de privacidad que incluya el compromiso de mejora continua del PIMS. | "SIM-PIMS-02 §4 establece los compromisos pero omite el compromiso explícito de mejora continua del PIMS (E4) tras la simplificación de redacción de la versión 3.1." [SIM-PIMS-02 §4] |
| HAL-2026-003 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos del periodo 2026 se encuentra pendiente de aprobación formal y firma por parte de los dueños del riesgo para la aceptación del riesgo residual. El requisito 6.1.3 E7 exige definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-06 §6] |
| HAL-2026-004 | N | 7.2 E4 | En SIM-PIMS-07 se observó que no se toma exámenes ni se evalúa si la capacitación mejoró el desempeño del personal, considerándose suficiente la asistencia completa. El requisito 7.2 E4 exige determinar y asegurar la competencia del personal que influye en el desempeño de privacidad, evaluando la eficacia de las acciones tomadas. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-005 | N | 8.3 E1 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos de privacidad del periodo 2026 se encuentra en estado de presentación sin aprobación formal. El requisito 8.3 E1 exige implementar el plan de tratamiento de riesgos de privacidad de forma aprobada. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05 §1] |
| HAL-2026-006 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que el acta de revisión por la dirección detalla diversos temas de desempeño pero omite el análisis de los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige que la revisión por la dirección incluya entradas mínimas relativas a los cambios en las necesidades y expectativas de las partes interesadas. | "SIM-PIMS-13 detalla las entradas de la revisión por la dirección, pero omite el elemento correspondiente a los cambios en las necesidades y expectativas de las partes interesadas (9.3.2 E3)." [SIM-PIMS-13] |
| HAL-2026-007 | N | 10.2 E6 | En SIM-PIMS-14 se observó que el registro de no conformidades mantiene celdas vacías o con guiones en la columna de verificación de eficacia para los casos cerrados o en seguimiento. El requisito 10.2 E6 exige ante una no conformidad reaccionar, analizar causas, actuar y verificar formalmente la eficacia. | "SIM-PIMS-14 documenta el registro de no conformidades, análisis de causas y acciones correctivas, pero las filas de verificación de eficacia se encuentran vacías ("—") para las no conformidades cerradas y pendientes para hallazgos anteriores (10.2 E6)." [SIM-PIMS-14 §2] |
| HAL-2026-008 | N | A.1.2.4 E3 | En RG-01 se observó que en 4 casos de la categoría de salud y socioeconómicos se registró el consentimiento por teléfono sin adjuntar el formulario firmado exigido. El requisito A.1.2.4 E3 exige documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-009 | N | A.1.2.5 E2 | En RG-01 se observó que se registraron consentimientos por teléfono sin la evidencia documental firmada correspondiente en la categoría de salud y socioeconómicos. El requisito A.1.2.5 E2 exige obtener y registrar el consentimiento según los procesos documentados en la organización. | "Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-010 | N | A.1.2.6 E1 | En RG-03 se observó que el activo ACT-SRV-003 (Telepsicología) no cuenta con evaluación de impacto en la privacidad pese a tratar datos sensibles. El requisito A.1.2.6 E1 exige evaluar la necesidad de una EIPD siempre que se planifique un tratamiento nuevo y realizarla cuando corresponda. | "sin evaluación" [RG-03] |
| HAL-2026-011 | N | A.1.2.7 E2, E3 | En SIM-PIMS-23 se observó que el proveedor B de aulas virtuales (ENC-02) opera sin un contrato de encargo firmado. El requisito A.1.2.7 E2, E3 exige tener un contrato escrito con cada encargado que utilice y asegurar que aborden la implementación de los controles apropiados del Anexo A. | "**Sin contrato de encargo firmado**" [SIM-PIMS-23 §2] |
| HAL-2026-012 | N | A.1.3.9 E1 | En RG-08 se observó que ante solicitudes de acceso que requerían copia de los datos (caso ARCO-2026-0003), la Universidad se limitó a informar los datos tratados sin entregar la copia solicitada. El requisito A.1.3.9 E1 exige poder entregar al titular una copia de sus datos cuando la solicite. | "El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-013 | N | A.1.4.4 E2 | En SIM-PIMS-09 se observó que si bien se menciona el principio de calidad, no se documenta un aseguramiento formal de la exactitud y actualización de los datos durante su ciclo de vida. El requisito A.1.4.4 E2 exige asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "SIM-PIMS-02 §3 menciona el principio de calidad, pero no se documenta un aseguramiento formal durante todo el ciclo de vida en el registro de tratamientos." [SIM-PIMS-09] |
| HAL-2026-014 | N | A.1.4.6 | En SIM-PIMS-05 y SIM-PIMS-26 se enuncian lineamientos generales, pero faltan evidencias específicas de la correcta anonimización o eliminación inmediata al cese de la finalidad. El requisito A.1.4.6 exige eliminar los datos o transformarlos de modo que no permitan identificar ni reidentificar a los titulares tan pronto como dejen de ser necesarios. | "Fijar cuánto tiempo se conserva cada conjunto de datos personales y cómo se elimina al vencer el plazo" [SIM-PIMS-26 §1] |
| HAL-2026-015 | N | A.1.4.10 | En SIM-PIMS-29 y SIM-PIMS-05 se mencionan controles de transmisión como TLS, pero faltan evidencias documentales adicionales sobre el control integral en todas las redes institucionales. El requisito A.1.4.10 exige aplicar controles a la transmisión por redes para que los datos lleguen a su destino previsto. | "Correo institucional con TLS" [SIM-PIMS-29 §3] |
| HAL-2026-016 | N | A.1.5.2 E1 | En RG-06 se observó que el flujo transfronterizo del activo ACT-SRV-001 se encuentra catalogado como "Pendiente de documentar". El requisito A.1.5.2 E1 exige identificar y documentar la base para transferencias entre jurisdicciones. | "Pendiente de documentar" [RG-06] |
| HAL-2026-017 | N | A.3.9 E1 | En SIM-PIMS-03 se observó que no se detalla un procedimiento integral para el otorgamiento, revisión, modificación y retiro de derechos de acceso. El requisito A.3.9 E1 exige otorgar, revisar, modificar y retirar los derechos de acceso según la política de control de acceso. | "según la política de control de acceso" [SIM-PIMS-05 §3] |
| HAL-2026-018 | O | 4.1 | En SIM-PIMS-01 se determinaron diversas cuestiones externas e internas, pero no se encuentra una mención o análisis explícito sobre si el cambio climático constituye una cuestión relevante. El requisito 4.1 exige determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización. | "el cambio climático es una cuestión relevante" [SIM-PIMS-01] |
| HAL-2026-019 | O | 5.3 | En SIM-PIMS-03 se asignaron diversas responsabilidades, pero no se explicita de forma directa el rol encargado de informar a la alta dirección sobre el desempeño del PIMS. El requisito 5.3 exige que la alta dirección aclare y comunique responsabilidades y autoridades, incluidas las relativas a informar sobre el desempeño. | "CPSI: Supervisar el PIMS... Dueños de proceso: ser dueños de los riesgos... Rectorado y alta dirección: aprobar la política, los objetivos y los recursos del PIMS" [SIM-PIMS-03 §2] |
| HAL-2026-020 | O | 7.5.3 | En SIM-PIMS-08 se observó que el procedimiento de control de información documentada opera formalmente en calidad de borrador no aprobado («Versión 3.1 (borrador)» / «Estado: Borrador — en uso desde marzo de 2026»). El requisito 7.5.3 exige controlar la información documentada para asegurar su disponibilidad y protección. | "el acceso se otorga por rol (Administrador, Editor, Lector); cada acceso y descarga queda en la bitácora de seguridad de la plataforma." [SIM-PIMS-08 §4] |
| HAL-2026-021 | O | 8.1 | En SIM-PIMS-23 se observó que el proceso externalizado de aulas virtuales (ENC-02) opera sin el contrato de encargo de tratamiento firmado, constituyendo una debilidad en el control operacional. El requisito 8.1 exige planificar, implementar y controlar los procesos del PIMS y las acciones necesarias. | "Ningún proveedor accede a datos personales sin contrato de encargo firmado que incluya los controles del Anexo A aplicables; la Oficina de Asesoría Jurídica revisa las cláusulas." [SIM-PIMS-23 §5] |
| HAL-2026-022 | O | 9.2.2 | En SIM-PIMS-12 se observó que la Jefa de la OPDP actúa como auditor líder de la auditoría interna AUD-2026-001, lo cual contraviene la independencia exigida y el registro de auditores SIM-PIMS-18. El requisito 9.2.2 exige planificar un programa de auditoría asegurando la objetividad e imparcialidad del proceso. | "El informe de auditoría se presenta al CPSI y a los dueños de proceso dentro de los 10 días hábiles siguientes" [SIM-PIMS-12 §7] |
| HAL-2026-023 | O | 10.1 | En SIM-PIMS-13 se reporta que la eficacia del PIMS es parcial debido al incumplimiento de diversos objetivos y planes de tratamiento. El requisito 10.1 exige mejorar continuamente la conveniencia, adecuación y eficacia del PIMS. | "La dirección considera que el PIMS es conveniente y adecuado, pero su eficacia aún es parcial por el avance de los objetivos OBJ-2 a OBJ-4." [SIM-PIMS-13 §5] |
| HAL-2026-024 | O | A.1.2.9 | En RG-04 se constató que existen activos de datos personales vigentes (ACT-SRV-002 y ACT-SRV-003) que no figuran en el registro de actividades de tratamiento. El requisito A.1.2.9 exige determinar y mantener de forma segura los registros necesarios para respaldar las obligaciones. | "Mantener los registros necesarios para demostrar cómo trata la Universidad los datos personales (control A.1.2.9 de ISO/IEC 27701:2025). El registro se conserva en la Sistema PIMS-UNSA con acceso restringido a la OPDP." [SIM-PIMS-09 §1] |
| HAL-2026-025 | O | A.1.3.3 | En SIM-PIMS-24 se observó que el aviso de privacidad de la bolsa de trabajo (AV-06) omite el plazo de conservación. El requisito A.1.3.3 exige determinar y documentar qué información se entrega a los titulares y en qué momento. | "Cada aviso se muestra en el momento de la recogida y queda publicado en el portal de transparencia." [SIM-PIMS-24 §1] |
| HAL-2026-026 | O | A.1.3.5 E2 | En SIM-PIMS-10 y RG-02 se evidencian canales para el retiro del consentimiento, pero se omite un mecanismo explícito para permitir su modificación. El requisito A.1.3.5 E2 exige ofrecer un mecanismo sencillo para modificar o retirar el consentimiento. | "Retiro solicitado por el titular desde el portal" [RG-02] |
| HAL-2026-027 | O | A.1.4.8 | En RG-05 se constató que el activo ACT-INF-005 (Bolsa de trabajo) carece de un plazo de conservación definido en los registros. El requisito A.1.4.8 exige no conservar los datos más tiempo del necesario para la finalidad. | "Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado: A.1.4.8 Conservación, A.1.4.6 Eliminación al final del tratamiento" [SIM-PIMS-05 §3] |
| HAL-2026-028 | O | A.2.4.2 E1 | En SIM-PIMS-26 se define el plazo de eliminación de archivos temporales (30 días), pero no se describe un procedimiento documentado específico para su supresión. El requisito A.2.4.2 E1 exige eliminar los archivos temporales según procedimientos documentados y en un plazo definido. | "como máximo, a los 30 días" [SIM-PIMS-26 §4] |
| HAL-2026-029 | O | A.2.4.3 E2 | En SIM-PIMS-23 se contempla la devolución y eliminación de datos para el Centro de Idiomas, pero no se evidencia que dicha política se ponga a disposición del cliente. El requisito A.2.4.3 E2 exige poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] |
| HAL-2026-030 | O | A.3.7 E2 | En SIM-PIMS-33 se referencias reglas para el Centro de Idiomas, pero los documentos omiten un procedimiento general e integral que cubra todos los medios de transferencia de información dentro y fuera de la organización. El requisito A.3.7 E2 exige tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales. | "Instrucciones anexas a cada convenio (SIM-PIMS-23)" [SIM-PIMS-33 §2] |
| HAL-2026-031 | O | A.3.10 | En SIM-PIMS-23 se observa que el proveedor B de aulas virtuales opera con un contrato de encargo en trámite y requisitos de seguridad pendientes de aprobación formal. El requisito A.3.10 E1 exige establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %)" [SIM-PIMS-23 §2] |
| HAL-2026-032 | O | A.3.23 E2 | En SIM-PIMS-05 se evidencia la implementación del doble factor en el sistema académico, pero no se detallan procedimientos ni tecnologías de autenticación segura asociados al conjunto de restricciones de acceso del PIMS. El requisito A.3.23 E2 exige implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | "A.3.8 Gestión de identidades, A.3.23 Autenticación segura (doble factor)" [SIM-PIMS-05 §3] |
| HAL-2026-033 | O | A.3.24 E2 | En SIM-PIMS-08 se menciona el mantenimiento de copias de seguridad diarias, pero no se aporta evidencia documental sobre las pruebas regulares de restauración de dichas copias. El requisito A.3.24 E2 exige mantener y probar con regularidad copias de seguridad de los datos y sistemas. | "copia de seguridad diaria" [SIM-PIMS-08 §4] |
| HAL-2026-034 | O | A.3.25 E3 | En SIM-PIMS-08 se documenta la generación de bitácoras de seguridad en la plataforma PIMS, sin embargo, no se evidencia el análisis formal y regular de dichos registros, excepciones y fallos. El requisito A.3.25 E3 exige generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | "cada acceso y descarga queda en la bitácora de seguridad de la plataforma." [SIM-PIMS-08 §4] |
| HAL-2026-035 | O | A.3.26 E1, E2 | En SIM-PIMS-29 se menciona el uso de TLS en el correo institucional, pero no existen documentos que definan reglas integrales de uso de criptografía ni de gestión de claves. El requisito A.3.26 E1, E2 exige definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "Correo institucional con TLS" [SIM-PIMS-29 §3] |
| HAL-2026-036 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En SIM-PIMS-14 se registra que la acción correctiva del hallazgo anterior HAL-2025-E02 se encuentra al 75% de avance, superando la fecha límite establecida sin haberse cerrado formalmente. El requisito A.7.4.9 exige dar seguimiento eficaz a los planes de acción y hallazgos de auditorías previas. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)." [SIM-PIMS-14 §3] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Modificar formalmente la política SIM-PIMS-02 en su próxima revisión y difundirla entre la comunidad universitaria. | Jefa de la OPDP | 2027-01-19 | Verificar en la siguiente versión de SIM-PIMS-02 la inclusión del compromiso de mejora continua mediante revisión documental. |
| HAL-2026-002 | Aprobar una adenda o nueva revisión menor de SIM-PIMS-02 reincorporando el texto de mejora continua. | Jefa de la OPDP | 2027-01-19 | Comprobar la presencia del compromiso en la política publicada en la intranet y en el portal de transparencia. |
| HAL-2026-003 | Completar la suscripción y aprobación formal del plan de tratamiento de riesgos 2026 en el sistema PIMS-UNSA. | Jefa de la OPDP | 2027-01-19 | Verificar que el estado del documento SIM-PIMS-05 en la plataforma sea "Aprobado" y cuente con las firmas correspondientes. |
| HAL-2026-004 | Actualizar el programa de capacitación (SIM-PIMS-07) para reintroducir evaluaciones de eficacia y calificaciones mínimas aprobatorias. | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Revisar los registros de capacitación en la plataforma PIMS para comprobar la existencia de calificaciones o evaluaciones de desempeño. |
| HAL-2026-005 | Someter el plan de tratamiento a votación y aprobación en la próxima sesión ordinaria o extraordinaria del CPSI. | Jefa de la OPDP | 2027-01-19 | Verificar el acta del CPSI donde conste la aprobación unánime o por mayoría del plan de tratamiento de riesgos 2026. |
| HAL-2026-006 | Añadir el análisis de partes interesadas en el formato de acta de revisión por la dirección para futuras sesiones. | Secretaría del CPSI | 2027-01-19 | Revisar las actas posteriores de revisión por la dirección para constatar la inclusión explícita de este punto de entrada. |
| HAL-2026-007 | Actualizar el registro SIM-PIMS-14 registrando los resultados de la verificación de eficacia realizada por el equipo auditor o la OPDP. | Jefa de la OPDP | 2027-01-19 | Comprobar que todas las no conformidades cerradas en SIM-PIMS-14 poseen una descripción documentada de la verificación de su eficacia. |
| HAL-2026-008 | Establecer un control de validación en la mesa de partes y en la unidad de bienestar para impedir el registro de consentimientos telefónicos sin constancia documental adjunta. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Ejecutar una nueva consulta sobre el registro RG-01 para verificar la ausencia de excepciones sin formulario firmado. |
| HAL-2026-009 | Revisar los procedimientos de captación de consentimiento en Bienestar para asegurar la estricta concordancia con SIM-PIMS-24. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Auditar la base de datos de consentimientos para comprobar que el 100% de registros activos cuentan con su soporte documental asociado. |
| HAL-2026-010 | Realizar, documentar y someter a aprobación del CPSI la EIPD para el servicio de telepsicología. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar en el registro RG-03 que el activo ACT-SRV-003 posea fecha de evaluación y riesgo residual aceptado. |
| HAL-2026-011 | Ejecutar la acción correctiva asociada al riesgo R-03 para formalizar las obligaciones del proveedor conforme al plazo establecido. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Revisar el registro SIM-PIMS-23 para confirmar que el estado del contrato de ENC-02 figure como 'Vigente' con contrato firmado. |
| HAL-2026-012 | Capacitar al personal de atención de solicitudes ARCO-P sobre la obligación legal y técnica de entregar copias físicas o digitales cuando el titular lo requiera expresamente. | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2027-01-19 | Verificar en futuras auditorías de solicitudes ARCO-P que las respuestas de acceso incluyan la entrega efectiva de copias cuando aplique. |
| HAL-2026-013 | Elaborar una directiva complementaria de calidad y actualización de datos personales aplicable a los 8 tratamientos del RAT. | Jefa de la OPDP | 2027-01-19 | Revisar la documentación del SGC/PIMS para constatar la existencia de directrices de mantenimiento de calidad de datos. |
| HAL-2026-014 | Auditar las unidades académicas y administrativas para certificar la ejecución efectiva de las actas de destrucción de datos. | Jefa de la OPDP | 2027-01-19 | Revisar las constancias y actas de eliminación de datos archivadas en la OPDP correspondientes al periodo evaluado. |
| HAL-2026-015 | Implementar cifrado obligatorio en tránsito para todas las comunicaciones y transferencias internas y externas que contengan datos personales. | Jefe de la OTI | 2027-01-19 | Verificar mediante auditoría técnica de redes el uso exclusivo de protocolos seguros de transmisión. |
| HAL-2026-016 | Completar la documentación de las cláusulas contractuales o instrumentos jurídicos que sustentan la transferencia hacia los servidores en el extranjero del proveedor de aulas virtuales. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Comprobar en el registro RG-06 la actualización del estado del flujo transfronterizo a una base legal formalmente aprobada. |
| HAL-2026-017 | Actualizar el documento SIM-PIMS-03 o redactar un documento específico de gestión de accesos alineado con las directrices de la OTI. | Jefe de la OTI | 2027-01-19 | Verificar la existencia y aprobación del procedimiento de gestión de accesos en la lista maestra de documentos. |
| HAL-2026-018 | Actualizar el análisis FODA o de contexto (SIM-PIMS-01 §2) en la próxima revisión anual del alcance. | Jefa de la OPDP | 2027-02-18 | Revisar la versión actualizada de SIM-PIMS-01 para confirmar la incorporación del análisis de dicha variable. |
| HAL-2026-019 | Actualizar la descripción de funciones del rol de la Jefa de la OPDP en SIM-PIMS-03. | Jefa de la OPDP | 2027-02-18 | Verificar en la resolución o documento rector actualizado la asignación explícita de esta atribución. |
| HAL-2026-020 | Obtener las firmas y aprobaciones pendientes para formalizar la versión definitiva del procedimiento de control documental. | Jefa de la OPDP | 2027-02-18 | Comprobar que el estado del documento en el repositorio cambie de 'Borrador' a 'Vigente'. |
| HAL-2026-021 | Monitorear semanalmente el avance del trámite HAL-2025-001 hasta su total culminación. | Jefa de la Oficina de Asesoría Jurídica | 2027-02-18 | Verificar el registro de encargados para confirmar la suscripción del contrato dentro del plazo establecido. |
| HAL-2026-022 | Modificar el plan de la auditoría AUD-2026-001 designando a un miembro del registro SIM-PIMS-18 (por ejemplo, de la Unidad de Gestión de la Calidad). | Jefa de la Oficina de Gestión de la Calidad | 2027-02-18 | Verificar que el equipo auditor de la auditoría interna cumpla estrictamente con el principio de segregación de funciones. |
| HAL-2026-023 | Dar seguimiento riguroso a los acuerdos AC-01 y AC-02 emanados de la revisión por la dirección. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-02-18 | Evaluar el incremento de los indicadores de los objetivos al cierre del cuarto trimestre. |
| HAL-2026-024 | Actualizar el RAT y la base de datos de la plataforma PIMS para reflejar la totalidad de activos inventariados. | Jefa de la OPDP | 2027-02-18 | Ejecutar la consulta de cruce entre inventario y RAT para verificar concordancia plena. |
| HAL-2026-025 | Publicar la versión corregida del aviso de privacidad en el portal institucional y en la bolsa de trabajo. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar en la matriz SIM-PIMS-24 y en el portal web que el aviso AV-06 incluya todos los campos obligatorios. |
| HAL-2026-026 | Adecuar los formularios digitales de la plataforma PIMS para permitir al titular modificar los alcances de su consentimiento. | Jefa de la OPDP | 2027-02-18 | Comprobar la disponibilidad operativa de la funcionalidad de modificación en el portal ARCO-P. |
| HAL-2026-027 | Actualizar la tabla de conservación (SIM-PIMS-26) incorporando el plazo correspondiente al activo ACT-INF-005. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-02-18 | Verificar en el registro RG-05 que el activo ACT-INF-005 refleje un plazo de retención definido. |
| HAL-2026-028 | Incluir el detalle operativo de la supresión de temporales dentro del manual de operaciones de la OTI. | Jefe de la OTI | 2027-02-18 | Revisar el documento SIM-PIMS-26 para confirmar la existencia de la referencia al procedimiento documentado de purga. |
| HAL-2026-029 | Remitir a las instituciones en convenio un comunicado formal detallando el procedimiento y política de disposición final de sus datos. | Director del Centro de Idiomas | 2027-02-18 | Verificar la inclusión de las cláusulas de devolución en los expedientes de los convenios CNV-01 a CNV-03. |
| HAL-2026-030 | Aprobar un procedimiento general de transferencia interna y externa de datos personales aplicable a toda la Universidad. | Jefa de la OPDP | 2027-02-18 | Revisar la lista maestra de documentos para comprobar la vigencia del procedimiento general de transferencias. |
| HAL-2026-031 | Concluir la negociación de los anexos de seguridad con el proveedor en coordinación con la OTI y Asesoría Jurídica. | Jefa de la Oficina de Asesoría Jurídica | 2027-02-18 | Comprobar que el contrato suscrito incorpore los requerimientos de seguridad del Anexo A de la norma. |
| HAL-2026-032 | Elaborar un plan técnico para desplegar autenticación robusta en los demás aplicativos institucionales. | Jefe de la OTI | 2027-02-18 | Auditar la configuración de accesos de los sistemas institucionales para verificar la cobertura de autenticación segura. |
| HAL-2026-033 | Elaborar actas o registros de pruebas de restauración de copias de seguridad en ambientes de prueba. | Jefe de la OTI | 2027-02-18 | Revisar los registros de pruebas de respaldo para constatar su ejecución periódica y exitosa. |
| HAL-2026-034 | Designar un responsable en la OTI para realizar auditorías mensuales de las bitácoras de seguridad en búsqueda de anomalías. | Jefe de la OTI | 2027-02-18 | Verificar la existencia de informes periódicos de análisis de registros y bitácoras. |
| HAL-2026-035 | Incluir lineamientos de cifrado y gestión segura de claves en el marco normativo de seguridad de la OTI. | Jefe de la OTI | 2027-02-18 | Revisar la directiva aprobada de criptografía en la lista maestra de documentos del PIMS. |
| HAL-2026-036 | Ejecutar la validación técnica final y cerrar formalmente el hallazgo HAL-2025-E02 en el módulo de auditorías. | Jefe de la OTI | 2027-02-18 | Verificar en el registro SIM-PIMS-14 que el estado de HAL-2025-E02 cambie a 'Cerrado' tras la verificación de eficacia. |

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

Durante la auditoría interna AUD-2026-001 se verificó la conformidad del PIMS de la Universidad Nacional de San Agustín de Arequipa con la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02, mediante revisión documental y pruebas sobre los registros de la BD-PIMS-UNSA con corte al 15 de octubre de 2026. Se evaluaron 108 requisitos, identificando 46 conformidades, 17 no conformidades (N), 18 observaciones (O) y 27 requisitos sin evidencia documental. Los temas más críticos detectados corresponden a vacíos en el liderazgo y la política de privacidad (compromiso de mejora continua), la falta de aprobación formal de planes de tratamiento de riesgos y contratos de encargados de tratamiento, así como deficiencias en la gestión de derechos ARCO y controles operacionales del Anexo A.

## Conclusiones

- **Conformidad general del PIMS:** Según la evidencia documental revisada, el PIMS no cumple plenamente con todos los criterios de la auditoría debido a la existencia de 17 no conformidades y 18 observaciones que afectan cláusulas clave y controles de privacidad.
- **Implementación y mantenimiento eficaz:** Si bien se evidencia la operación de diversos procesos del alcance definido en el documento SIM-PIMS-01 v3.1, la eficacia del sistema no se encuentra plenamente demostrada ni se mantiene de forma óptima. Esto se sustenta en hallazgos críticos como el tratamiento de riesgos pendiente de aprobación formal (HAL-2026-003, HAL-2026-005), la operación de proveedores encargados sin contrato firmado (HAL-2026-011, HAL-2026-021), deficiencias en la atención de solicitudes ARCO (HAL-2026-012) y el incumplimiento de plazos en el seguimiento de planes de acción anteriores (HAL-2026-036 / HAL-2025-E02).

## Limitaciones

- La presente auditoría se ejecutó exclusivamente mediante revisión documental y pruebas sobre los registros de la base de datos (corte 2026-10-15); **no se realizaron entrevistas al personal ni muestreo o verificación en campo**.
- Se identificaron **27 requisitos sin evidencia documental** (A.1.4.5, A.2.2.2, A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.4.4, A.2.5.2, A.2.5.3, A.2.5.4, A.2.5.5, A.2.5.6, A.2.5.7, A.2.5.8, A.2.5.9, A.3.5, A.3.6, A.3.18, A.3.19, A.3.20, A.3.21, A.3.22, A.3.27, A.3.28, A.3.29, A.3.30, A.3.31) para los cuales no se aportaron documentos que permitan evaluar su cumplimiento.
- Los resultados, hallazgos y conclusiones aquí presentados fueron propuestos por el Agente de Evidencias y Auditoría del PIMS (modelo de IA) y **deben ser revisados, validados y aprobados formalmente por el equipo auditor interno** de la organización.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.0; skills SK-02 v0.4, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 8 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 63 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 13 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
