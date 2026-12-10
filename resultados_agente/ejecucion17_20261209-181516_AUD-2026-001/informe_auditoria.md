# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 192 observaciones (ver `verificacion.md`).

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
| Conformes | 51 |
| Ítems con resultado N / O / M | 20 / 13 / 1 |
| Sin evidencia suficiente | 23 |
| Hallazgos redactados N / O / M | 21 / 15 / 1 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 §1 e historial de cambios muestran que el procedimiento de incidentes fue actualizado para incorporar la adecuación normativa y los controles aplicables. | SK-02 (O) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-18 §5 establece explícitamente que el personal de la OPDP y de la OTI no está habilitado para auditar el PIMS, garantizando la independencia requerida. | SK-02 (O) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 e historial de cambios confirman la inclusión de los 78 controles del Anexo A de ISO/IEC 27701:2025 en la declaración de aplicabilidad. | SK-02 (N) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.1 E2 | En SIM-PIMS-01 se observó que SIM-PIMS-01 §2 y §4 detallan las cuestiones externas e internas y los roles de responsable y encargado, pero no determinan si el cambio climático es una cuestión relevante. El requisito 4.1 E2 exige Determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización en el tratamiento. | "CE-1 / Ley N.° 29733 de Protección de Datos Personales y su reglamento (D.S. N.° 016-2024-JUS)" [SIM-PIMS-01 §2] |
| HAL-2026-002 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que SIM-PIMS-05 detalla el proceso de tratamiento de riesgos y el Anexo A, pero SIM-PIMS-05 §6 evidencia que el plan se encuentra pendiente de la firma de los dueños de riesgo y de la aceptación de los riesgos residuales por parte del comité. El requisito 6.1.3 E7 exige Definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-06 §6] |
| HAL-2026-003 | N | 7.5.2 E3 | En SIM-PIMS-08 se observó que SIM-PIMS-08 define los criterios de creación y actualización, pero la evidencia documental y [RG-09] muestran que documentos clave como SIM-PIMS-05 y SIM-PIMS-08 se encuentran en uso sin la aprobación formal requerida. El requisito 7.5.2 E3 exige Al crear o actualizar documentos, asegurar identificación, formato y aprobación. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05 § Campo] |
| HAL-2026-004 | N | 8.1 | En SIM-PIMS-23 se observó que SIM-PIMS-01, SIM-PIMS-03, SIM-PIMS-04, SIM-PIMS-23 y SIM-PIMS-30 planifican e implementan el control de procesos y cambios, aunque existen incidencias operativas documentadas de proveedores sin contrato firmado (como ENC-02 / HAL-2025-001). El requisito 8.1 exige Planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "ENC-02 / Proveedor B de aulas virtuales (simulado) / Plataforma de aulas virtuales / ACT-SRV-001 / 2025-02-03 / — / Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-005 | N | 8.3 E1 | En SIM-PIMS-05 se observó que SIM-PIMS-05 §6 evidencia que el plan de tratamiento de riesgos de privacidad se encuentra en ejecución pero pendiente de aprobación formal y aceptación de riesgo residual por el CPSI, incumpliendo la implementación formal requerida. El requisito 8.3 E1 exige Implementar el plan de tratamiento de riesgos de privacidad. | "Estado / Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05 § Campo] |
| HAL-2026-006 | N | 9.1 | En SIM-PIMS-06 se observó que SIM-PIMS-06, SIM-PIMS-13 y SIM-PIMS-32 determinan qué, cómo y cuándo se mide, conservan la información documentada y evalúan el desempeño y la eficacia del PIMS. El requisito 9.1 exige Determinar qué, cómo y cuándo se mide y evaluar el desempeño del PIMS. | "OBJ-1 / Atender a tiempo las solicitudes de los titulares \ / % de solicitudes ARCO-P respondidas dentro del plazo interno; meta ≥ 95 %" [SIM-PIMS-06 §2] |
| HAL-2026-007 | N | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que SIM-PIMS-12 planifica y mantiene un programa de auditoría que incluye frecuencia, métodos, responsabilidades, requisitos, consideración de procesos y resultados previos, objetivos, alcance, criterios y objetividad. El requisito 9.2.2 exige Planificar y mantener un programa de auditoría con contenidos mínimos. | " / Frecuencia, métodos, responsabilidades, requisitos de planificación e informes / " [SIM-PIMS-12] |
| HAL-2026-008 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que SIM-PIMS-13 §3 incluye la mayoría de entradas de la revisión por la dirección, pero no registra explícitamente los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige La revisión por la dirección incluye entradas mínimas. | "Los acuerdos AC-2025-01 a AC-2025-03 de la revisión del 2025-12-15 se cumplieron." [SIM-PIMS-13 §3.1] |
| HAL-2026-009 | N | 10.2 E6 | En SIM-PIMS-14 se observó que SIM-PIMS-14 registra las no conformidades, reacciones, causas, evaluación de similares, acciones y cambios, pero la columna de verificación de eficacia muestra «—» en las no conformidades cerradas de 2026. El requisito 10.2 E6 exige Ante una no conformidad, reaccionar, analizar causas, actuar y verificar la eficacia. | " / NC-2026-01 / 2026-04-14 / Incidente INC-2026-002 (suplantación de cuenta en Servicios Académicos) / Cuentas del personal sin doble factor de autenticación / Se bloqueó la cuenta y se cambiaron las contraseñas / " [SIM-PIMS-14 §2] |
| HAL-2026-010 | N | A.1.2.4 E3 | En SIM-PIMS-09 se observó que SIM-PIMS-09 §2 y SIM-PIMS-24 §3 documentan el proceso, pero el registro RG-01 evidencia excepciones de consentimientos vigentes sin soporte de otorgamiento. El requisito A.1.2.4 E3 exige Documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "RAT-03 Bienestar universitario · Responsable · Estudiantes · Datos de salud y socioeconómicos (sensibles) · Otorgar becas, comedor y atención médica · Consentimiento expreso por escrito" [SIM-PIMS-09 §2] |
| HAL-2026-011 | N | A.1.2.5 E2 | En SIM-PIMS-09 se observó que SIM-PIMS-09 §2 define la obtención, pero RG-01 evidencia que se registraron consentimientos sin respaldo físico o constancia. El requisito A.1.2.5 E2 exige Obtener y registrar el consentimiento según los procesos documentados. | "Excepciones: consentimientos vigentes sin evidencia del otorgamiento [...] C-017 / Salud y socioeconómicos / Consentimiento expreso por escrito / AV-03 v3.0 / 2026-03-11 / Presencial / — / Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-012 | N | A.1.2.6 E1 | En SIM-PIMS-04 se observó que SIM-PIMS-04 §2 y SIM-PIMS-30 §6 planifican la EIPD, pero el registro RG-03 evidencia que el activo ACT-SRV-003 carece de evaluación. El requisito A.1.2.6 E1 exige Evaluar la necesidad de una evaluación de impacto en la privacidad siempre que se planifique un tratamiento nuevo o un cambio en uno existente, y realizarla cuando corresponda. | "ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación" [RG-03] |
| HAL-2026-013 | N | A.1.2.7 E2 | En SIM-PIMS-23 se observó que SIM-PIMS-23 §2 identifica al proveedor de aulas virtuales sin contrato de encargo firmado (ENC-02). El requisito A.1.2.7 E2 exige Tener un contrato escrito con cada encargado que utilice y asegurar que esos contratos aborden la implementación de los controles apropiados del Anexo A (ver Tabla A.2). | "ENC-02 / Proveedor B de aulas virtuales (simulado) / Plataforma de aulas virtuales / ACT-SRV-001 / 2025-02-03 / — / Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado / Extranjero" [SIM-PIMS-23 §2] |
| HAL-2026-014 | N | A.1.3.3 | En SIM-PIMS-24 se observó que SIM-PIMS-24 §1 y §2 especifican el contenido de los avisos y el momento de su entrega. El requisito A.1.3.3 exige Determinar y documentar qué información se entrega a los titulares y en qué momento. | "1. Identificación y contacto del responsable. · 2. Finalidad. · 3. Base legal. · 4. Destinatarios y transferencias. · 5. Plazo de conservación. · 6. Derechos ARCO-P y cómo ejercerlos. · 7. Consecuencias de no dar los datos." [SIM-PIMS-24 §2] |
| HAL-2026-015 | N | A.1.3.5 E2 | En SIM-PIMS-10 se observó que RG-02 respalda el retiro, pero no se evidencia en los documentos un mecanismo específico para modificar el consentimiento. El requisito A.1.3.5 E2 exige Ofrecer un mecanismo para modificar o retirar el consentimiento. | "Retiros de consentimientos [...] Retiro solicitado por le titular desde el portal" [RG-02] |
| HAL-2026-016 | N | A.1.3.9 E1 | En SIM-PIMS-10 se observó que SIM-PIMS-10 §2 define cómo solicitar el acceso, pero la prueba RG-08 evidencia que en una solicitud de acceso se negó la entrega de copia de los datos. El requisito A.1.3.9 E1 exige Poder entregar al titular una copia de sus datos cuando la solicite. | "ARCO-2026-0003 / Acceso / Gestión de personal / 2026-01-16 / 2026-01-30 / 10 / Atendida en plazo [...] El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-017 | N | A.1.4.8 E2 | En SIM-PIMS-26 se observó que SIM-PIMS-26 §2 fija plazos para la mayoría de activos, pero RG-05 muestra que la base de la bolsa de trabajo carece de plazo definido. El requisito A.1.4.8 E2 exige No conservar los datos más tiempo del necesario para la finalidad. | "ACT-INF-005 · Base de egresados y bolsa de trabajo · — · —" [RG-05] |
| HAL-2026-018 | N | A.1.5.2 E1 | En SIM-PIMS-23 se observó que RG-06 evidencia que el flujo transfronterizo del activo ACT-SRV-001 tiene la base pendiente de documentar. El requisito A.1.5.2 E1 exige Identificar y documentar la base para transferencias entre jurisdicciones. | "Pendiente de documentar" [RG-06] |
| HAL-2026-019 | N | A.2.5.9 E2 | En SIM-PIMS-23 se observó que SIM-PIMS-23 §4 registra los convenios y la ausencia de subcontratistas, pero no describe el procedimiento operativo para notificar cambios de subcontratistas ante una autorización general. El requisito A.2.5.9 E2 exige Con autorización general escrita, informar al cliente los cambios de subcontratistas para que pueda oponerse. | " / CNV-03 / Institución en convenio simulada 3 / 2025-08-01 / Instrucciones anexas al convenio (2025) / Devolver resultados y borrar en 30 días / Ninguno / " [SIM-PIMS-23 §4] |
| HAL-2026-020 | N | A.3.9 | En SIM-PIMS-03 se observó que SIM-PIMS-03 §2 y §3 mencionan el bloqueo de cuentas y la configuración de roles, pero carecen de una política integral de control de acceso que detalle el otorgamiento, revisión y retiro de permisos. El requisito A.3.9 exige Otorgar, revisar, modificar y retirar los derechos de acceso según la política de control de acceso. | "Bloquear cuentas comprometidas" [SIM-PIMS-03 §2] |
| HAL-2026-021 | N | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 se observó que SIM-PIMS-05 §5 e historial de cambios confirman la inclusión de los 78 controles del Anexo A de ISO/IEC 27701:2025 en la declaración de aplicabilidad. El requisito P-6.1.3.d (seguimiento de HAL-2025-E01) exige Verificación de HAL-2025-E01 (O, AUD-2025-002, requisito P-6.1.3.d de ISO/IEC 27701:2025): No hay plan de transición a ISO/IEC 27701:2025; la declaración de aplicabilidad conserva los controles de 2019. | "Declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025 (HAL-2025-E01)." [SIM-PIMS-05 §Historial de cambios] |
| HAL-2026-022 | O | 4.2 | En SIM-PIMS-01 se observó que SIM-PIMS-01 §5 identifica las partes interesadas, sus requisitos, cuáles se atienden en el PIMS e incluye a los titulares. El requisito 4.2 exige Determinar las partes interesadas, sus requisitos y cuáles se atienden con el PIMS. | " / Parte interesada / Requisitos relevantes / ¿Se aborda en el PIMS? / " [SIM-PIMS-01 §5] |
| HAL-2026-023 | O | 4.3 | En SIM-PIMS-01 se observó que SIM-PIMS-01 §6 define los límites, la aplicabilidad considerando el contexto y los requisitos, incluye el tratamiento de datos personales y se encuentra documentado. El requisito 4.3 exige Determinar los límites y la aplicabilidad del PIMS. | "**Incluye** el tratamiento de datos personales en los siguientes procesos: 1. Admisión (postulantes). 2. Matrícula y registro académico (incluye las aulas virtuales). 3. Bienestar universitario (incluye datos de salud y socioeconómicos). 4. Gestión de personal docente y administrativo. 5. Gestión de la investigación (registro de proyectos, investigadores y participantes). 6. Bolsa de trabajo y seguimiento de egresados. 7. Exámenes del Centro de Idiomas para instituciones en convenio (rol de encargado)." [SIM-PIMS-01 §6] |
| HAL-2026-024 | O | 5.2 | En SIM-PIMS-02 se observó que SIM-PIMS-02 establece la política de privacidad, su adecuación al propósito, marco de objetivos, compromisos de cumplimiento normativo, disponibilidad documentada y difusión interna y externa; sin embargo, en su versión v3.1 omitió explícitamente el compromiso de mejora continua del PIMS que contenía la versión v3.0. El requisito 5.2 exige La alta dirección establece una política de privacidad con contenidos mínimos y la difunde. | "Mejorar continuamente el PIMS con los resultados de las auditorías, la revisión por la dirección y las acciones correctivas." [SIM-PIMS-02 v3.0 (versión anterior)] |
| HAL-2026-025 | O | 6.2 | En SIM-PIMS-06 se observó que SIM-PIMS-06 establece los objetivos de privacidad coherentes, medibles, considerados con los requisitos, planificados, comunicados, actualizados, documentados y con plan de acción. El requisito 6.2 exige Establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "Establecer los objetivos de privacidad del año 2026, coherentes con la política de privacidad (SIM-PIMS-02)" [SIM-PIMS-06 §1] |
| HAL-2026-026 | O | 7.2 E4 | En SIM-PIMS-07 se observó que SIM-PIMS-07 y SIM-PIMS-31 determinan la competencia, acciones y registros, pero SIM-PIMS-07 §3 contradice la evaluación de la eficacia de las acciones. El requisito 7.2 E4 exige Determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-027 | O | 7.5.3 E7 | En SIM-PIMS-08 se observó que SIM-PIMS-08 §4 regula la disponibilidad, protección, distribución, almacenamiento, control de cambios y conservación, pero omite el elemento de control específico sobre los documentos de origen externo fuera de su simple registro en lista maestra. El requisito 7.5.3 E7 exige Controlar la información documentada para su disponibilidad y protección. | "las normas y leyes aplicables (Ley N.° 29733, D.S. N.° 016-2024-JUS, ISO/IEC 27701:2025) se registran en la lista maestra con la categoría «Externo»." [SIM-PIMS-08 §4] |
| HAL-2026-028 | O | 9.3.3 | En SIM-PIMS-13 se observó que SIM-PIMS-13 §4 documenta los resultados de la revisión incluyendo decisiones sobre oportunidades de mejora y necesidad de cambios en el PIMS. El requisito 9.3.3 exige Los resultados incluyen decisiones de mejora y cambios, documentados. | " / AC-01 / Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2) / Director General de Administración / 2026-08-31 / " [SIM-PIMS-13 §4] |
| HAL-2026-029 | O | A.1.4.4 E2 | En SIM-PIMS-02 se observó que SIM-PIMS-02 §3 declara el compromiso de mantener exactos los datos, pero SIM-PIMS-09 §2 no documenta el aseguramiento durante todo el ciclo de vida. El requisito A.1.4.4 E2 exige Asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-030 | O | A.2.4.3 E2 | En SIM-PIMS-23 se observó que SIM-PIMS-23 §4 indica plazos de borrado o devolución en los convenios, pero no menciona que la política esté a disposición del cliente. El requisito A.2.4.3 E2 exige Poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] |
| HAL-2026-031 | O | A.3.7 | En SIM-PIMS-02 se observó que SIM-PIMS-02 §1 y §2 establecen el alcance y la aplicación general, pero no desarrollan de manera integral las reglas y procedimientos específicos para todas las transferencias de datos internas y externas. El requisito A.3.7 exige Tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | "La Universidad Nacional de San Agustín de Arequipa trata datos personales de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes para cumplir su misión de formación, investigación y extensión." [SIM-PIMS-02 §1] |
| HAL-2026-032 | O | A.3.17 | En SIM-PIMS-07 se observó que SIM-PIMS-07 §2, §3 y §4 detallan las acciones de formación, concienciación y actualización según la función de cada perfil. El requisito A.3.17 exige Dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | "Campaña «Tus datos, nuestra responsabilidad» (mayo a octubre de 2026) difunde mensualmente..." [SIM-PIMS-07 §4] |
| HAL-2026-033 | O | A.3.23 E2 | En SIM-PIMS-05 se observó que SIM-PIMS-05 §5 incluye la autenticación segura para el riesgo R-01, pero no detalla su sujeción a las restricciones de acceso. El requisito A.3.23 E2 exige Implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | "A.3.23 Autenticación segura / Sí / Riesgo R-01 / Sí" [SIM-PIMS-05 §5] |
| HAL-2026-034 | O | A.3.26 E2, E3 | En SIM-PIMS-05 se observó que SIM-PIMS-05 §3 menciona el control A.3.26 asociado al riesgo R-05, pero no define las reglas de criptografía, la gestión de claves ni su implementación completa. El requisito A.3.26 E2, E3 exige Definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "A.1.4.10 Controles de transmisión, A.3.26 Criptografía / Jefe de la OTI / 2026-10-31 / 75 %" [SIM-PIMS-05 §3] |
| HAL-2026-035 | O | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que SIM-PIMS-11 §1 e historial de cambios muestran que el procedimiento de incidentes fue actualizado para incorporar la adecuación normativa y los controles aplicables. El requisito DS016-2024 (seguimiento de HAL-2025-002) exige Verificación de HAL-2025-002 (O, AUD-2025-001, requisito DS016-2024 de Ley N.° 29733): El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. | "Actualización por el reglamento vigente (HAL-2025-002). Adecuación a ISO/IEC 27701:2025." [SIM-PIMS-11 §Historial de cambios] |
| HAL-2026-036 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En core_auditactionplan se observó que la acción correctiva del hallazgo HAL-2025-E02 se encuentra al 75 % de avance, habiendo vencido el plazo el 2026-10-31 sin haberse cerrado formalmente. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige Verificación de HAL-2025-E02: Se envían listas de notas con datos personales por correo sin cifrar. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)." [SIM-PIMS-14 §3] |
| HAL-2026-037 | M | A.1.3.11 E2 | En SIM-PIMS-05 se observó que SIM-PIMS-05 §5 identifica que no se realizan tratamientos automatizados, por lo que las obligaciones derivadas no aplican. El requisito A.1.3.11 E2 exige Identificar las obligaciones derivadas de decisiones basadas solo en tratamiento automatizado y demostrar cómo se atienden. | "A.1.3.11 Decisiones automatizadas / No / La Universidad no toma decisiones basadas únicamente en tratamiento automatizado; la admisión incluye revisión humana de resultados / —" [SIM-PIMS-05 §5] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Revisar con el equipo directivo el impacto potencial del cambio climático en el PIMS y actualizar SIM-PIMS-01. | Jefa de la OPDP | 2027-01-19 | Verificar que la siguiente revisión de SIM-PIMS-01 incorpore la evaluación del cambio climático como cuestión del contexto. |
| HAL-2026-002 | Conocar a la firma y aceptación de los riesgos residuales en el CPSI. | Presidente del CPSI | 2027-01-19 | Comprobar que el plan de tratamiento de riesgos cuenta con las firmas formales y la aceptación del riesgo residual en el acta del CPSI. |
| HAL-2026-003 | Tramitar la aprobación formal ante la instancia correspondiente (Consejo Universitario o CPSI según aplique). | Jefa de la OPDP | 2027-01-19 | Verificar en la lista maestra y en los encabezados que todos los documentos en uso cuenten con la aprobación formal registrada. |
| HAL-2026-004 | Realizar seguimiento estricto al avance de la suscripción del contrato a través de Asesoría Jurídica. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Validar que el contrato de encargo con el proveedor ENC-02 esté firmado y registrado en SIM-PIMS-23 antes de la fecha compromiso. |
| HAL-2026-005 | Obtener la aprobación del plan de tratamiento y la aceptación de los riesgos residuales por el comité. | Presidente del CPSI | 2027-01-19 | Verificar que el acta del CPSI refleje la aprobación expresa del plan de tratamiento de riesgos de privacidad. |
| HAL-2026-006 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Comprobar que todas las mediciones previstas cuenten con respaldo documental completo en el registro correspondiente. |
| HAL-2026-007 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar la actualización del programa de auditoría con los contenidos mínimos debidamente explicitados. |
| HAL-2026-008 | Actualizar la plantilla y el procedimiento de revisión por la dirección para asegurar el registro de esta entrada. | Secretaría del CPSI | 2027-01-19 | Verificar que las actas posteriores de revisión por la dirección incluyan explícitamente esta entrada requerida. |
| HAL-2026-009 | Establecer un control para que ninguna no conformidad se marque como cerrada sin la respectiva verificación de eficacia documentada. | Jefa de la OPDP | 2027-01-19 | Auditar el registro de no conformidades para comprobar que todas las NC cerradas cuentan con su respectiva evidencia de verificación de eficacia. |
| HAL-2026-010 | Contactar a los titulares involucrados en las excepciones C-017, C-020, C-022 y C-024 para recabar el consentimiento firmado o documentar la constancia. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar en una nueva consulta a RG-01 la subsanación de las excepciones de consentimiento sin soporte. |
| HAL-2026-011 | Capacitar al personal de Bienestar en el cumplimiento estricto del procedimiento de registro de consentimientos. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Comprobar mediante muestreo posterior que no se ingresen registros de consentimiento huérfanos de evidencia. |
| HAL-2026-012 | Ejecutar la evaluación de impacto en la privacidad y someterla a aprobación del CPSI antes de continuar operando el servicio. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar en el registro RG-03 que el activo ACT-SRV-003 cuenta con su EIPD aprobada y vigente. |
| HAL-2026-013 | Gestionar la suscripción de las cláusulas de encargo requeridas con el apoyo de Asesoría Jurídica. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Confirmar la firma del contrato y su registro sin observaciones en SIM-PIMS-23. |
| HAL-2026-014 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar que la matriz de avisos contenga toda la evidencia exigida por la norma. |
| HAL-2026-015 | Actualizar el procedimiento SIM-PIMS-10 para incluir expresamente el mecanismo de modificación de consentimientos. | Jefa de la OPDP | 2027-01-19 | Verificar la implementación y publicación del canal o procedimiento para modificar el consentimiento. |
| HAL-2026-016 | Revisar los casos pasados de solicitudes de acceso y emitir la copia correspondiente a los titulares que la solicitaron y no la recibieron. | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2027-01-19 | Verificar mediante una muestra de solicitudes de acceso que se adjunte la copia de los datos en las respuestas. |
| HAL-2026-017 | Establecer el criterio y plazo de conservación para los datos de la bolsa de trabajo con el dueño del proceso. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-01-19 | Verificar la actualización de la tabla de conservación con el plazo definido para el activo ACT-INF-005. |
| HAL-2026-018 | Completar la revisión legal del contrato de encargo para formalizar la base de la transferencia internacional de datos. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar en RG-06 que el estado del flujo transfronterizo pase de pendiente a debidamente documentado. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar que los convenios y documentos relacionados prevean la notificación de cambios de subcontratistas. |
| HAL-2026-020 | Diseñar la directiva interna de control de acceso en coordinación con la OTI. | Jefe de la OTI | 2027-01-19 | Verificar la aprobación y publicación de la política integral de control de acceso. |
| HAL-2026-021 | Cerrar el seguimiento del hallazgo anterior en el registro de no conformidades. | Jefa de la OPDP | 2027-01-19 | Verificar la vigencia de la declaración de aplicabilidad con los 78 controles en la plataforma PIMS. |
| HAL-2026-022 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar que la revisión anual de la matriz de partes interesadas se mantenga al día. |
| HAL-2026-023 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar que el alcance formalmente aprobado se mantenga alineado con los procesos activos. |
| HAL-2026-024 | Tramitar ante el Consejo Universitario la inclusión del párrafo de mejora continua en la política de privacidad (SIM-PIMS-02). | Jefa de la OPDP | 2027-02-18 | Verificar que la versión vigente de la política de privacidad contenga expresamente el compromiso de mejora continua. |
| HAL-2026-025 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar el seguimiento trimestral de los objetivos en los informes del CPSI. |
| HAL-2026-026 | Actualizar el programa de capacitación para incluir evaluaciones obligatorias de asimilación de conocimientos. | Jefe de la Unidad de Recursos Humanos | 2027-02-18 | Verificar que los registros de capacitación incluyan la calificación o evaluación de eficacia posterior. |
| HAL-2026-027 | Actualizar SIM-PIMS-08 para incluir pautas específicas sobre el control operativo de la normativa y documentos externos. | Jefa de la OPDP | 2027-02-18 | Verificar la inclusión de los controles para documentos externos en la próxima revisión del procedimiento. |
| HAL-2026-028 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar que las decisiones de mejora cuenten con responsable y plazo asignado en las actas. |
| HAL-2026-029 | Revisar los procesos para documentar los mecanismos de actualización y corrección de datos personales. | Jefa de la OPDP | 2027-02-18 | Verificar que el registro de actividades incluya explícitamente los controles de exactitud por activo. |
| HAL-2026-030 | Actualizar los anexos de los convenios del Centro de Idiomas para clarificar la disponibilidad de la política de eliminación segura. | Director del Centro de Idiomas | 2027-02-18 | Verificar que los convenios suscritos incluyan la cláusula de disposición de la política al cliente. |
| HAL-2026-031 | Diseñar la normativa de flujos y transferencias de datos en coordinación con Asesoría Jurídica. | Jefa de la Oficina de Asesoría Jurídica | 2027-02-18 | Verificar la aprobación y publicación del procedimiento de transferencias de datos personales. |
| HAL-2026-032 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar el cumplimiento de los porcentajes de participación previstos en el plan de capacitación. |
| HAL-2026-033 | Detallar en la declaración de aplicabilidad y los planes técnicos la asociación entre doble factor y control de acceso. | Jefe de la OTI | 2027-02-18 | Verificar que la documentación de seguridad relacione correctamente la autenticación con las restricciones de acceso. |
| HAL-2026-034 | Elaborar la directiva de uso de criptografía y cifrado de datos en tránsito y en reposo. | Jefe de la OTI | 2027-02-18 | Verificar la implementación y aprobación de las reglas de criptografía y gestión de claves. |
| HAL-2026-035 | Validar la plena operatividad de los plazos de notificación incorporados en SIM-PIMS-11. | Jefa de la OPDP | 2027-02-18 | Comprobar la eficacia de la actualización de incidentes ante eventos reales o simulados. |
| HAL-2026-036 | Requerir al jefe de la OTI la culminación y cierre urgente del plan de acción vencido. | Jefe de la OTI | 2027-02-18 | Comprobar mediante prueba técnica que las listas de notas se transmiten exclusivamente de forma cifrada. |
| HAL-2026-037 | Causa por determinar con el dueño del proceso | Por designar | 2027-03-20 | Verificar que la exclusión de decisiones automatizadas se mantenga válida en los procesos de la Universidad. |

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

Se auditó el Sistema de Gestión de Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa (AUD-2026-001) para verificar su conformidad con la norma ISO/IEC 27701:2025 y los documentos normativos internos, sobre la base de una revisión documental con corte al 15 de octubre de 2026. Sobre un total de 108 requisitos verificados, se determinaron 51 conformidades, 20 no conformidades (N), 13 observaciones (O), 1 oportunidad de mejora (M) y 23 requisitos sin evidencia; asimismo, se realizó el seguimiento de 5 hallazgos de auditorías anteriores, de los cuales 1 se encuentra en plazo y 4 fueron reabiertos por no ser eficaces. Los temas más críticos identificados corresponden a la falta de aprobación formal de documentos clave y planes de tratamiento de riesgos, debilidades en los procesos de consentimiento y derechos de los titulares, y la ausencia de contratos formales de encargo con proveedores.

## Conclusiones

- **Conformidad con los criterios:** Con base en la evidencia documental revisada, el PIMS de la institución **no cumple plenamente** con los requisitos de las cláusulas 4 a 10 y los controles del Anexo A de ISO/IEC 27701:2025, evidenciándose brechas significativas documentadas en los hallazgos HAL-2026-001 a HAL-2026-037.
- **Implementación y eficacia:** La revisión documental evidencia que, si bien se cuenta con una estructura normativa y documental implementada de manera general, el PIMS **no se mantiene eficazmente en su totalidad**, dado que se detectaron documentos y planes clave en uso sin aprobación formal (HAL-2026-003, HAL-2026-005), seguimiento incompleto de la eficacia en la gestión de no conformidades (HAL-2026-009) y la ineficacia de cuatro acciones correctivas de auditorías anteriores que debieron ser reabiertas (HAL-2026-021, HAL-2026-035, HAL-2026-036 y el reabierto HAL-2026-007).
- **Gestión de terceros y derechos de los titulares:** Se constató la persistencia de debilidades operativas y documentales críticas, tales como la operación de proveedores sin contrato de encargo firmado (HAL-2026-013) y deficiencias en el registro y soporte de consentimientos y atención a solicitudes de acceso de los titulares (HAL-2026-010, HAL-2026-011, HAL-2026-016), lo cual afecta directamente la conformidad en los procesos del alcance.

## Limitaciones

- **Requisitos sin evidencia:** Se identificaron 23 requisitos sin evidencia documental aportada para su evaluación (A.1.4.5, A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.5.2, A.2.5.3, A.2.5.4, A.2.5.5, A.2.5.6, A.3.6, A.3.18, A.3.19, A.3.20, A.3.21, A.3.22, A.3.24, A.3.25, A.3.27, A.3.28, A.3.29, A.3.30, A.3.31).
- **Alcance de la auditoría:** La auditoría se limitó exclusivamente a una revisión documental y análisis sobre los registros de la base de datos (corte 2026-10-15); **no se realizaron entrevistas al personal ni muestreo o verificaciones en campo**.
- **Naturaleza de los resultados:** Los hallazgos, conteos, clasificaciones y conclusiones presentados en este informe son una **propuesta generada por un agente de inteligencia artificial** (AEA-PIMS) y **deben ser revisados, evaluados y ratificados formalmente por el equipo auditor interno** de la organización.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.2; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 192 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 16 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
