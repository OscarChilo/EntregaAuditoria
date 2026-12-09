# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 179 observaciones (ver `verificacion.md`).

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
| Conformes | 41 |
| Ítems con resultado N / O / M | 22 / 23 / 0 |
| Sin evidencia suficiente | 20 |
| Hallazgos redactados N / O / M | 23 / 25 / 0 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 incluye el historial de cambios que declara la actualización por el reglamento vigente y describe su propósito y los controles aplicables, pero el documento operativo no detalla los criterios ni los plazos de notificación del reglamento de la Ley N.° 29733. | SK-02 (O) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-18 establece la regla de que el personal que administra el PIMS no audita sus propios procesos, pero SIM-PIMS-12 asigna a la Jefa de la OPDP (quien administra el PIMS) como auditor líder de la auditoría interna AUD-2026-001. | SK-02 (O) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 documenta en su historial de cambios y en su sección 5 que la declaración completa con los 78 controles del Anexo A de ISO/IEC 27701:2025 se mantiene en la plataforma PIMS. | SK-02 (N) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.1 | En SIM-PIMS-01 se observó que determina las cuestiones externas e internas, pero SIM-PIMS-01 no incluye este elemento específico en su texto. El requisito 4.1 exige Determinar las cuestiones externas e internas que afectan al PIMS y el rol de la organización en el tratamiento. | "No menciona expresamente el cambio climático, pero SIM-PIMS-01 no incluye este elemento específico en su texto." [SIM-PIMS-01 §2-3] |
| HAL-2026-002 | N | 5.3 | En SIM-PIMS-03 se observó que la Jefa de la OPDP tiene responsabilidades asignadas, pero existen elementos sin evidencia verificable en cuanto a la comunicación integral de las funciones específicas de supervisión e informe a la alta dirección. El requisito 5.3 exige La alta dirección asigna y comunica responsabilidades y autoridades, incluidas dos específicas. | " / Jefa de la Oficina de Protección de Datos Personales (Oficial de Datos Personales) / Jefa de la OPDP (Oficial de Datos Personales) (persona simulada) / ... informar a la alta dirección sobre el desempeño del PIMS ... / " [SIM-PIMS-03 §2] |
| HAL-2026-003 | N | 6.1.3 E6, E7 | En SIM-PIMS-05 se observó que la aprobación del plan por los dueños de riesgo y la aceptación de los riesgos residuales se encuentran pendientes. El requisito 6.1.3 E6, E7 exige Definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-004 | N | 7.5.2 E3 | En SIM-PIMS-05 y RG-09 se observó que los documentos vigentes del PIMS incluyen registros sin aprobación formal o en estado de borrador/pendiente. El requisito 7.5.2 E3 exige Al crear o actualizar documentos, asegurar identificación, formato y aprobación. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05] |
| HAL-2026-005 | N | 7.5.3 E7 | En SIM-PIMS-08 se observó que el procedimiento de control documental no especifica la identificación ni el control de los documentos de origen externo. El requisito 7.5.3 E7 exige Controlar la información documentada para su disponibilidad y protección. | "los documentos vigentes se consultan en el módulo Gestión Documental del Sistema PIMS-UNSA; la versión impresa no está controlada" [SIM-PIMS-08 §4] |
| HAL-2026-006 | N | 8.3 E1 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos de privacidad del periodo 2026 se encuentra pendiente de aprobación formal y de la aceptación del riesgo residual. El requisito 8.3 E1 exige Implementar el plan de tratamiento de riesgos de privacidad. | "Presentado al CPSI; pendiente de aprobación" [SIM-PIMS-05 §1] |
| HAL-2026-007 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que el acta omite explícitamente el elemento E3 referente a los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige La revisión por la dirección incluye entradas mínimas. | "Los acuerdos AC-2025-01 a AC-2025-03 de la revisión del 2025-12-15 se cumplieron" [SIM-PIMS-13 §3.1] |
| HAL-2026-008 | N | 10.2 E6 | En SIM-PIMS-14 se observó que el registro no incluye la verificación de la eficacia de las acciones correctivas implementadas para las no conformidades. El requisito 10.2 E6 exige Ante una no conformidad, reaccionar, analizar causas, actuar y verificar la eficacia. | "Se bloqueó la cuenta y se cambiaron las contraseñas" [SIM-PIMS-14 §2] |
| HAL-2026-009 | N | A.1.2.4 E3 | En RG-01 se observó que existen consentimientos sin evidencia del otorgamiento para la categoría de salud y socioeconómicos. El requisito A.1.2.4 E1 exige Documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "4 excepción(es): C-017, C-020, C-022, C-024" [RG-01] |
| HAL-2026-010 | N | A.1.2.5 E2 | En RG-01 se observó que el registro de consentimientos presenta excepciones con fichas no adjuntadas adecuadamente. El requisito A.1.2.5 E2 exige Obtener y registrar el consentimiento según los procesos documentados. | "4 excepción(es): C-017, C-020, C-022, C-024" [RG-01] |
| HAL-2026-011 | N | A.1.2.6 E1 | En RG-03 se observó que el activo ACT-SRV-003 de telepsicología carece de la evaluación de impacto requerida. El requisito A.1.2.6 E1 exige Evaluar la necesidad de una evaluación de impacto en la privacidad siempre que se planifique un tratamiento nuevo o un cambio en uno existente, y realizarla cuando corresponda. | "ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación" [RG-03] |
| HAL-2026-012 | N | A.1.2.7 E2 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales opera sin un contrato de encargo formalmente firmado. El requisito A.1.2.7 E2 exige Tener un contrato escrito con cada encargado que utilice y asegurar que esos contratos aborden la implementación de los controles apropiados del Anexo A (ver Tabla A.2). | "ENC-02 / Proveedor B de aulas virtuales (simulado) / Plataforma de aulas virtuales / ACT-SRV-001 / 2025-02-03 / — / Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-013 | N | A.1.3.9 E1 | En RG-08 se observó que en solicitudes de acceso evaluadas no se entregó físicamente o digitalmente una copia de los datos al titular. El requisito A.1.3.9 E1 exige Poder entregar al titular una copia de sus datos cuando la solicite. | "El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-014 | N | A.1.4.8 E1, E2 | En SIM-PIMS-26 se observó que la bolsa de trabajo carece de un plazo de conservación definido y de método de eliminación. El requisito A.1.4.8 E1, E2 exige No conservar los datos más tiempo del necesario para la finalidad. | " / ACT-INF-005 / RAT-06 / Base de egresados y bolsa de trabajo / — / — / " [SIM-PIMS-26 §2] |
| HAL-2026-015 | N | A.1.5.2 E1 | En RG-06 se observó que el flujo transfronterizo del activo de aulas virtuales tiene su base legal como pendiente de documentar. El requisito A.1.5.2 E1 exige Identificar y documentar la base para transferencias entre jurisdicciones. | " / ACT-SRV-001 / Plataforma de aulas virtuales en la nube / Estados Unidos (simulado) / Proveedor de la plataforma (encargado) / Pendiente de documentar / " [RG-06] |
| HAL-2026-016 | N | A.3.9 | En SIM-PIMS-03 se observó que carece de un procedimiento formal documentado para el ciclo completo de gestión de accesos. El requisito A.3.9 exige Otorgar, revisar, modificar y retirar los derechos de acceso según la política de control de acceso. | "Los roles están configurados en la plataforma PIMS como «Administrador» (OPDP) y «Editor» (dueños de proceso)." [SIM-PIMS-03 §3] |
| HAL-2026-017 | N | A.3.10 | En SIM-PIMS-05 se observó que el acuerdo de seguridad con el proveedor crítico de aulas virtuales se encuentra pendiente de formalización. El requisito A.3.10 exige Establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "A.3.10 Seguridad en acuerdos con proveedores" [SIM-PIMS-05 §3] |
| HAL-2026-018 | N | A.3.18 E2, E3 | En SIM-PIMS-05 se observó que el sistema no evidencia la identificación, revisión regular ni la firma de acuerdos de confidencialidad con el personal y terceros. El requisito A.3.18 E2, E3 exige Identificar, documentar, revisar y firmar acuerdos de confidencialidad con el personal y terceros. | "SIM-PIMS-02 Política de privacidad de la información" [SIM-PIMS-02 §2] |
| HAL-2026-019 | N | A.3.22 | En SIM-PIMS-29 se observó que la protección de datos en dispositivos de usuario se limita a un inventario sin detallar medidas técnicas de seguridad. El requisito A.3.22 exige Proteger los datos almacenados, tratados o accesibles en los dispositivos de los usuarios. | "SIM-PIMS-29 R-24 / 3 / 1 / Bajo (3) / Inventario de equipos" [SIM-PIMS-29 §3] |
| HAL-2026-020 | N | A.3.24 E2 | En SIM-PIMS-08 se observó que se mantienen copias de seguridad diarias pero no se evidencia su prueba regular. El requisito A.3.24 E2 exige Mantener y probar con regularidad copias de seguridad de los datos y sistemas. | "SIM-PIMS-08 Almacenamiento y preservación: los archivos se guardan en el servidor de la OTI con copia de seguridad diaria." [SIM-PIMS-08 §4] |
| HAL-2026-021 | N | A.3.25 E3 | En SIM-PIMS-08 se observó que se generan bitácoras de seguridad, mas no se evidencia su análisis sistemático periódico. El requisito A.3.25 E3 exige Generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | "SIM-PIMS-08 protección y acceso: el acceso se otorga por rol (Administrador, Editor, Lector); cada acceso y descarga queda en la bitácora de seguridad de la plataforma." [SIM-PIMS-08 §4] |
| HAL-2026-022 | N | A.3.26 E2 | En SIM-PIMS-05 se observó que el uso de criptografía se aborda de forma parcial a través de la mitigación del riesgo R-05, sin un marco formal de reglas y gestión de claves. El requisito A.3.26 E1 exige Definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "SIM-PIMS-05 R-05 Envío de listas de notas por correo sin cifrar / Alto (8) / Mitigar / A.1.4.10 Controles de transmisión, A.3.26 Criptografía" [SIM-PIMS-05 §3] |
| HAL-2026-023 | N | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 se observó que la declaración completa con los 78 controles del Anexo A de ISO/IEC 27701:2025 se mantiene en la plataforma PIMS (atención de HAL-2025-E01). El requisito P-6.1.3.d (seguimiento de HAL-2025-E01) exige Verificación de HAL-2025-E01 (O, AUD-2025-002, requisito P-6.1.3.d de ISO/IEC 27701:2025): No hay plan de transición a ISO/IEC 27701:2025; la declaración de aplicabilidad conserva los controles de 2019. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01)." [SIM-PIMS-05 §5] |
| HAL-2026-024 | O | 4.3 | En SIM-PIMS-01 se observó que el documento define los procesos y su alcance, considerando las cuestiones y los requisitos exigidos, y se encuentra documentado como información controlada. El requisito 4.3 exige Determinar los límites y la aplicabilidad del PIMS. | "**Incluye** el tratamiento de datos personales en los siguientes procesos: 1. Admisión (postulantes). 2. Matrícula y registro académico (incluye las aulas virtuales). 3. Bienestar universitario (incluye datos de salud y socioeconómicos). 4. Gestión de personal docente y administrativo. 5. Gestión de la investigación (registro de proyectos, investigadores y participantes). 6. Bolsa de trabajo y seguimiento de egresados. 7. Exámenes del Centro de Idiomas para instituciones en convenio (rol de encargado)." [SIM-PIMS-01 §6] |
| HAL-2026-025 | O | 5.1 | En SIM-PIMS-02 se observó que se demuestra el compromiso de la alta dirección, la integración en procesos, los recursos, la comunicación y el apoyo a los roles de dirección y mejora continua. El requisito 5.1 exige La alta dirección demuestra liderazgo y compromiso con el PIMS. | "- **Fijar objetivos de privacidad** anuales, coherentes con esta política, que se aprueban en el Comité de Privacidad y Seguridad de la Información (CPSI) y se publican en SIM-PIMS-06." [SIM-PIMS-02 §4] |
| HAL-2026-026 | O | 5.2 | En SIM-PIMS-02 se observó que la política de privacidad se establece con contenidos mínimos y se difunde internamente y a las partes interesadas. El requisito 5.2 exige La alta dirección establece una política de privacidad con contenidos mínimos y la difunde. | "La Universidad Nacional de San Agustín de Arequipa trata datos personales de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes para cumplir su misión de formación, investigación y extensión." [SIM-PIMS-02 §1] |
| HAL-2026-027 | O | 6.2 | En SIM-PIMS-06 se observó que se establecen los objetivos y el plan detallado con todas las características requeridas, encontrándose documentados y comunicados. El requisito 6.2 exige Establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "Establecer los objetivos de privacidad del año 2026, coherentes con la política de privacidad (SIM-PIMS-02), y el plan para lograrlos, según la cláusula 6.2 de ISO/IEC 27701:2025." [SIM-PIMS-06 §1] |
| HAL-2026-028 | O | 7.2 E4 | En SIM-PIMS-07 se observó que el documento indica contradicciones respecto a la evaluación de la eficacia de las acciones de formación al no medirse el desempeño posterior. El requisito 7.2 E4 exige Determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso" [SIM-PIMS-07 §3] |
| HAL-2026-029 | O | 8.1 | En SIM-PIMS-23 se observó que el proceso de control de servicios externos presenta deficiencias al operar un proveedor crítico de aulas virtuales sin contrato firmado. El requisito 8.1 exige Planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "ENC-02 / Proveedor B de aulas virtuales (simulado) / Plataforma de aulas virtuales / ACT-SRV-001 / 2025-02-03 / — / Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-030 | O | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que el programa detalla la frecuencia, métodos, responsabilidades, informes, objetivos, alcance, criterios y objetividad de los auditores. El requisito 9.2.2 exige Planificar y mantener un programa de auditoría con contenidos mínimos. | " / AUD-2026-001 / Interna / Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección / Cláusulas 4 a 10 y controles aplicables del Anexo A de ISO/IEC 27701:2025; política SIM-PIMS-02; Ley N.° 29733 / Procesos del alcance SIM-PIMS-01 / 2026-11-09 al 2026-11-20 / Jefa de la OPDP / Analista de la OPDP; un especialista de la OTI / " [SIM-PIMS-12 §3] |
| HAL-2026-031 | O | 9.3.3 | En SIM-PIMS-13 se observó que se documentan formalmente los resultados de la revisión, incluyendo decisiones sobre oportunidades de mejora y cambios necesarios en el PIMS. El requisito 9.3.3 exige Los resultados incluyen decisiones de mejora y cambios, documentados. | " / AC-01 / Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2) / Director General de Administración / 2026-08-31 / " [SIM-PIMS-13 §4] |
| HAL-2026-032 | O | A.1.3.5 E2 | En SIM-PIMS-10 se observó que el procedimiento no detalla un mecanismo específico para modificar el consentimiento, enfocándose en el retiro. El requisito A.1.3.5 E2 exige Ofrecer un mecanismo para modificar o retirar el consentimiento. | "Retiro solicitado por el titular desde el portal" [RG-02] |
| HAL-2026-033 | O | A.1.4.2 E2 | En SIM-PIMS-05 se observó que falta documentar explícitamente el control A.1.4.2 en la declaración de aplicabilidad. El requisito A.1.4.2 E2 exige Limitar la recolección al mínimo relevante, proporcional y necesario. | "2. Proporcionalidad: se recogen solo los datos necesarios." [SIM-PIMS-02 §3] |
| HAL-2026-034 | O | A.1.4.3 E2 | En SIM-PIMS-05 se observó que falta documentar explícitamente el control A.1.4.3 en la declaración de aplicabilidad. El requisito A.1.4.3 E2 exige Limitar el tratamiento a lo adecuado, relevante y necesario. | "1. Legalidad y finalidad: los datos se tratan solo para finalidades determinadas, explícitas y lícitas." [SIM-PIMS-02 §3] |
| HAL-2026-035 | O | A.1.4.4 E2 | En SIM-PIMS-05 se observó que falta documentar el control A.1.4.4 en la declaración de aplicabilidad. El requisito A.1.4.4 E2 exige Asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "3. Calidad: los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-036 | O | A.1.4.6 E1, E2 | En SIM-PIMS-26 se observó que falta el procedimiento documentado y la descripción explícita de eliminación para respaldar los controles. El requisito A.1.4.6 E1, E2 exige Eliminar los datos o transformarlos de modo que no permitan identificar ni reidentificar a los titulares, tan pronto como dejen de ser necesarios para las finalidades identificadas. | " / ACT-INF-005 / RAT-06 / Base de egresados y bolsa de trabajo / — / — / " [SIM-PIMS-26 §2] |
| HAL-2026-037 | O | A.1.4.10 E2 | En SIM-PIMS-05 se observó que falta documentar explícitamente los controles de transmisión por redes en la SoA. El requisito A.1.4.10 E2 exige Aplicar controles a la transmisión por redes para que los datos lleguen a su destino previsto. | "R-05 Envío de listas de notas por correo sin cifrar [...] A.1.4.10 Controles de transmisión, A.3.26 Criptografía" [SIM-PIMS-05 §3] |
| HAL-2026-038 | O | A.2.4.2 E1 | En SIM-PIMS-26 se observó que define el plazo general pero omite un procedimiento documentado específico para archivos temporales derivados de encargos. El requisito A.2.4.2 E1 exige Eliminar los archivos temporales según procedimientos documentados y en un plazo definido. | "Las exportaciones y copias de trabajo con datos personales se borran al terminar la tarea y, como máximo, a los 30 días; la OTI purga las carpetas temporales de los servidores cada mes." [SIM-PIMS-26 §4] |
| HAL-2026-039 | O | A.2.4.3 E2 | En SIM-PIMS-23 se observó que se describe la devolución y eliminación pero no evidencia que la política respectiva esté a disposición del cliente. El requisito A.2.4.3 E2 exige Poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] |
| HAL-2026-040 | O | A.3.4 E1 | En SIM-PIMS-03 se observó que falta el texto descriptivo formal del requisito de asignación en la sección principal del documento. El requisito A.3.4 E1 exige Definir y asignar roles y responsabilidades de seguridad sobre el tratamiento de datos. | "La resolución de designación se publicó en la intranet el 2026-03-10. Cada dueño de proceso recibió por correo institucional la descripción de su rol." [SIM-PIMS-03 §3] |
| HAL-2026-041 | O | A.3.5 | En SIM-PIMS-01 se observó que carece de un esquema explícito de clasificación de información que integre los datos personales. El requisito A.3.5 exige Clasificar la información según sus necesidades de seguridad, considerando los datos personales. | " / Clasificación / Uso interno / " [SIM-PIMS-01] |
| HAL-2026-042 | O | A.3.7 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales opera sin contrato firmado, incumpliendo las reglas de transferencia externa. El requisito A.3.7 exige Tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | "Ningún proveedor accede a datos personales sin contrato de encargo firmado que incluya los controles del Anexo A aplicables" [SIM-PIMS-23 §5] |
| HAL-2026-043 | O | A.3.11 E1, E2 | En SIM-PIMS-11 y SIM-PIMS-03 se observó que falta documentar formalmente la definición del proceso y asignación de roles en las secciones indicadas. El requisito A.3.11 E1, E2 exige Planificar la gestión de incidentes definiendo, estableciendo y comunicando procesos, roles y responsabilidades. | "Cualquier trabajador o estudiante que detecte un incidente lo reporta de inmediato: en el módulo Incidentes de la plataforma PIMS, o al correo incidentes@unsa-simulada.example" [SIM-PIMS-11 §3] |
| HAL-2026-044 | O | A.3.13 E1 | En SIM-PIMS-33 se observó que falta el texto explícito de identificación en el apartado principal de propósito del documento legal. El requisito A.3.13 E1 exige Documentar y mantener actualizados los requisitos legales, regulatorios y contractuales de seguridad y el enfoque para cumplirlos. | "RAT (SIM-PIMS-09), avisos (SIM-PIMS-24), consentimientos (SIM-PIMS-21), ARCO-P (SIM-PIMS-10 y 25)" [SIM-PIMS-33 §2] |
| HAL-2026-045 | O | A.3.14 | En SIM-PIMS-05 y SIM-PIMS-14 se observó que las medidas de protección física de los registros fallaron temporalmente en la unidad de Bienestar. El requisito A.3.14 exige Proteger los registros del tratamiento contra pérdida, destrucción, falsificación y acceso o divulgación no autorizados. | "A.3.14 Protección de registros" [SIM-PIMS-05 §3] |
| HAL-2026-046 | O | A.3.17 E1 | En SIM-PIMS-07 se observó que falta el texto descriptivo general de formación en la sección inicial de propósito del plan. El requisito A.3.17 E1 exige Dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | "Campaña «Tus datos, nuestra responsabilidad» (mayo a octubre de 2026)" [SIM-PIMS-07 §4] |
| HAL-2026-047 | O | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que el documento operativo no detalla los criterios ni los plazos de notificación del reglamento de la Ley N.° 29733 (seguimiento de HAL-2025-002). El requisito DS016-2024 (seguimiento de HAL-2025-002) exige Verificación de HAL-2025-002 (O, AUD-2025-001, requisito DS016-2024 de Ley N.° 29733): El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. | "Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales (controles A.3.11 y A.3.12 de ISO/IEC 27701:2025). Elaborado por la Oficina de Tecnologías de la Información (OTI)." [SIM-PIMS-11 §1] |
| HAL-2026-048 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En core_auditactionplan se observó que la acción correctiva del HAL-2025-E02 sobre cifrado de listas de notas se encuentra vencida sin cerrar. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige Verificación de HAL-2025-E02: Se envían listas de notas con datos personales por correo sin cifrar. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)." |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Modificar el procedimiento de determinación de contexto para incorporar factores climáticos y ambientales. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en la próxima revisión del documento SIM-PIMS-01 la incorporación y análisis de la cuestión climática. |
| HAL-2026-002 | Actualizar los registros de notificación de cargos detallando expresamente las dos autoridades específicas exigidas por la norma. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Revisar los acuses de recibo de las comunicaciones de funciones en la intranet institucional. |
| HAL-2026-003 | Establecer un flujo automatizado en la plataforma PIMS para asegurar la firma oportuna de los planes de tratamiento de riesgos. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar que el documento SIM-PIMS-05 cuente con el estado de aprobado y las firmas correspondientes en el registro. |
| HAL-2026-004 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en la lista maestra que todos los documentos operativamente vigentes posean la aprobación formal registrada. |
| HAL-2026-005 | Actualizar el procedimiento de control documental para estipular la recepción, registro y vigencia de documentos externos. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Revisar que la lista maestra incorpore y controle debidamente los documentos de origen externo. |
| HAL-2026-006 | Causa por determinar con el dueño del proceso | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar la aprobación formal del plan de tratamiento en el acta de la siguiente sesión del comité. |
| HAL-2026-007 | Actualizar la plantilla de la minuta de revisión por la dirección para obligar el registro del análisis de partes interesadas. | Secretaría del CPSI | 2027-01-19 | Revisar las actas subsiguientes del CPSI para constatar la inclusión obligatoria de este elemento de entrada. |
| HAL-2026-008 | Establecer una rutina de seguimiento posterior para auditar el resultado de las acciones correctivas cerradas. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar que el registro de no conformidades contenga evidencias documentadas del resultado de las acciones correctivas. |
| HAL-2026-009 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Ejecutar una nueva consulta sobre el registro de consentimientos para verificar la subsanación de las excepciones C-017, C-020, C-022 y C-024. |
| HAL-2026-010 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Revisar el módulo de consentimientos para comprobar que no existan registros sin respaldo documental. |
| HAL-2026-011 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar la inclusión de la EIPD del activo ACT-SRV-003 en el registro de la plataforma PIMS. |
| HAL-2026-012 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la firma del contrato de encargo en el registro SIM-PIMS-23 antes de la fecha límite establecida. |
| HAL-2026-013 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Auditar las respuestas a solicitudes de acceso posteriores para asegurar la entrega efectiva de copias de datos. |
| HAL-2026-014 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-01-19 | Verificar la actualización del documento SIM-PIMS-26 con los plazos e indicadores de conservación para la bolsa de trabajo. |
| HAL-2026-015 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-01-19 | Comprobar que el registro RG-06 refleje la base legal debidamente documentada sin estados pendientes. |
| HAL-2026-016 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Revisar la inclusión del nuevo procedimiento de control de accesos en la lista maestra de la plataforma. |
| HAL-2026-017 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la suscripción del acuerdo de seguridad anexo al contrato del proveedor de la nube. |
| HAL-2026-018 | Causa por determinar con el dueño del proceso | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Auditar los legajos del personal para verificar la existencia de los acuerdos de confidencialidad firmados. |
| HAL-2026-019 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Verificar la implementación de controles de cifrado en una muestra de equipos portátiles inventariados. |
| HAL-2026-020 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Revisar los reportes de pruebas de restauración de bases de datos y respaldos en la OTI. |
| HAL-2026-021 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Comprobar la existencia de actas o reportes de revisión de registros de eventos de seguridad. |
| HAL-2026-022 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-01-19 | Revisar la aprobación formal de la directiva criptográfica institucional. |
| HAL-2026-023 | Mantener actualizada la Matriz de Brecha en la plataforma PIMS. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar la vigencia de los 78 controles en el SoA electrónico. |
| HAL-2026-024 | Mantener el alcance actualizado conforme a la revisión periódica del SGC. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la vigencia del alcance en el documento SIM-PIMS-01 durante la próxima auditoría. |
| HAL-2026-025 | Continuar con el respaldo directivo en las sesiones del CPSI y la revisión por la dirección. | Alta dirección | 2027-02-18 | Comprobar la participación de la alta dirección en la próxima revisión anual del sistema. |
| HAL-2026-026 | Mantener la publicación accesible de la política en los portales institucionales. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la accesibilidad pública de la política de privacidad en la web institucional. |
| HAL-2026-027 | Realizar el seguimiento periódico de los indicadores asociados en las sesiones trimestrales del CPSI. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar el cumplimiento de las metas de los objetivos al finalizar el periodo anual. |
| HAL-2026-028 | Causa por determinar con el dueño del proceso | Jefe de la Unidad de Recursos Humanos | 2027-02-18 | Comprobar que los registros de capacitación incluyan calificaciones o evaluaciones de efectividad del aprendizaje. |
| HAL-2026-029 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Revisar la vigencia y estatus de los contratos en el registro de proveedores. |
| HAL-2026-030 | Ejecutar las auditorías internas de acuerdo con el cronograma planificado. | Oficina de Gestión de la Calidad | 2027-02-18 | Verificar la ejecución del programa de auditoría en los plazos establecidos. |
| HAL-2026-031 | Hacer seguimiento a los acuerdos derivados de la revisión directiva. | Secretaría del CPSI | 2027-02-18 | Verificar el cumplimiento de los acuerdos adoptados en la revisión por la dirección. |
| HAL-2026-032 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar que el canal digital de atención incorpore opciones claras para la modificación de datos y consentimientos. |
| HAL-2026-033 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Revisar la SoA actualizada para constatar la inclusión formal del control de limitación de recolección. |
| HAL-2026-034 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la presencia del control en la matriz SoA de la plataforma PIMS. |
| HAL-2026-035 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Constatar la inclusión del control en el SoA mediante auditoría documental. |
| HAL-2026-036 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Revisar la aprobación del documento de procedimiento de eliminación de datos. |
| HAL-2026-037 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la actualización del SoA en la plataforma PIMS. |
| HAL-2026-038 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Revisar la versión actualizada del documento SIM-PIMS-26. |
| HAL-2026-039 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Verificar la remisión de la política de eliminación a las instituciones comitentes. |
| HAL-2026-040 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Revisar la redacción del documento SIM-PIMS-03 tras su modificación. |
| HAL-2026-041 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la inclusión de la clasificación de datos personales en los manuales documentales. |
| HAL-2026-042 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Comprobar la regularización contractual del proveedor de aulas virtuales. |
| HAL-2026-043 | Causa por determinar con el dueño del proceso | Oficina de Tecnologías de la Información (OTI) | 2027-02-18 | Revisar la estructura del documento de gestión de incidentes. |
| HAL-2026-044 | Causa por determinar con el dueño del proceso | Oficina de Asesoría Jurídica | 2027-02-18 | Verificar la actualización del documento normativo. |
| HAL-2026-045 | Causa por determinar con el dueño del proceso | Jefa de la Unidad de Salud y Psicopedagogía | 2027-02-18 | Inspeccionar las oficinas de Bienestar para corroborar el almacenamiento seguro de la documentación física. |
| HAL-2026-046 | Causa por determinar con el dueño del proceso | Jefe de la Unidad de Recursos Humanos | 2027-02-18 | Revisar la versión corregida del programa de capacitación. |
| HAL-2026-047 | Causa por determinar con el dueño del proceso | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la inclusión de los plazos reglamentarios en el procedimiento SIM-PIMS-11. |
| HAL-2026-048 | Causa por determinar con el dueño del proceso | Jefe de la OTI | 2027-02-18 | Verificar la implementación técnica de las reglas de envío seguro y el cierre del plan de acción en el registro. |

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

Se ejecutó la auditoría interna del PIMS de la Universidad Nacional de San Agustín de Arequipa (AUD-2026-001) con el objetivo de verificar la conformidad del Sistema de Gestión con la norma ISO/IEC 27701:2025 antes de la revisión por la dirección. Se evaluaron 108 requisitos mediante revisión documental exclusiva, identificando 41 conformidades, 22 no conformidades (N), 23 observaciones (O), 0 oportunidades de mejora (M) y 20 requisitos sin evidencia. Los temas más críticos se concentran en la falta de formalización en la aprobación de planes de tratamiento de riesgos, deficiencias en el control y contratación de proveedores externos críticos, y la gestión de consentimientos y evaluaciones de impacto en la privacidad.

## Conclusiones

- **Conformidad general y eficacia:** Con base en la evidencia documental revisada, el PIMS de la UNSA se encuentra parcialmente implementado y presenta deficiencias significativas que impiden concluir que se mantiene eficazmente. Esto se fundamenta en la existencia de 22 no conformidades y 20 requisitos sin evidencia.
- **Tratamiento de riesgos y controles (Cláusula 6 y Anexo A):** El PIMS incumple requisitos esenciales de planificación y tratamiento, evidenciado en hallazgos críticos como el plan de tratamiento de riesgos de privacidad pendiente de aprobación formal y aceptación de riesgos residuales (HAL-2026-003, HAL-2026-006), así como la falta de contratos formales de encargo con proveedores críticos (HAL-2026-012, HAL-2026-017).
- **Seguimiento de hallazgos previos (ISO 19011 6.7):** El sistema muestra debilidades en la corrección de deficiencias pasadas, ya que se constató la reapertura de hallazgos anteriores por falta de eficacia o por mantenerse pendientes, tales como HAL-2025-002 (reabierto en HAL-2026-047), HAL-2025-003 (reabierto en HAL-2026-030), HAL-2025-E01 (reabierto en HAL-2026-023) y HAL-2025-E02 (reabierto en HAL-2026-048).
- **Gestión documental y control operativo (Cláusula 7 y 8):** Se identificaron debilidades en el control de información documentada con registros sin aprobación formal o en estado de borrador (HAL-2026-004), así como deficiencias en la verificación de la eficacia de acciones correctivas (HAL-2026-008).

## Limitaciones

- La auditoría se basó exclusivamente en la revisión documental proporcionada (corte 2026-10-15); no se realizaron entrevistas al personal ni muestreo o verificación en campo.
- Se identificaron 20 requisitos «Sin evidencia» (A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.4.4, A.2.5.2, A.2.5.3, A.2.5.4, A.2.5.5, A.2.5.6, A.2.5.9, A.3.6, A.3.19, A.3.20, A.3.21, A.3.27, A.3.28, A.3.29, A.3.30, A.3.31), sobre los cuales no fue posible emitir un juicio de conformidad.
- Los resultados y propuestas de hallazgos fueron generados por un agente de inteligencia artificial (AEA-PIMS) con base en los datos y documentos provistos, por lo que su análisis, validación y adopción final son responsabilidad exclusiva del equipo auditor interno de la organización.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 179 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 16 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
