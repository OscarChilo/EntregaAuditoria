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
| Conformes | 41 |
| Ítems con resultado N / O / M | 28 / 17 / 1 |
| Sin evidencia suficiente | 19 |
| Hallazgos redactados N / O / M | 29 / 18 / 1 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (1 / 3 / 1) |
| Hallazgos que reabren uno anterior | 3 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 §Historial de cambios registra la actualización por HAL-2025-002, pero el texto vigente no incluye los criterios ni los plazos de notificación del reglamento. | SK-02 (N) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-18 §5 establece que la OPDP y la OTI no están habilitadas para auditar el PIMS, cumpliendo la acción correctiva. | SK-02 (O) |
| HAL-2025-E01 | AUD-2025-002 | O | [EFICAZ] | SIM-PIMS-05 §5 e historial de cambios confirman la elaboración de la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025. | SK-02 (Conforme) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.3 | En SIM-PIMS-01 se observó que SIM-PIMS-01_contexto_y_alcance_v3.1_2026.md. El requisito 4.3 exige Determinar los límites y la aplicabilidad del PIMS. | "SIM-PIMS-01_contexto_y_alcance_v3.1_2026.md" [SIM-PIMS-01] |
| HAL-2026-002 | N | 5.1 | En SIM-PIMS-02 se observó que SIM-PIMS-02 y SIM-PIMS-03 demuestran el liderazgo y compromiso de la alta dirección, aunque la promoción explícita de la mejora continua no se encuentra expresamente redactada en los compromisos de la política vigente. El requisito 5.1 exige La alta dirección demuestra liderazgo y compromiso con el PIMS. | "Promoción de la mejora continua" [SIM-PIMS-02 §4 no menciona...] |
| HAL-2026-003 | N | 5.2 E4 | En SIM-PIMS-02 se observó que SIM-PIMS-02 establece la política de privacidad, su difusión y contenidos, pero carece del compromiso explícito de mejora continua del PIMS. El requisito 5.2 E4 exige La alta dirección establece una política de privacidad con contenidos mínimos y la difunde. | Falta [SIM-PIMS-02 §4] |
| HAL-2026-004 | N | 5.3 E3 | En SIM-PIMS-03 se observó que SIM-PIMS-03 asigna roles en la alta dirección, comités y OPDP, pero el rol asignado no incluye la responsabilidad específica de informar a la alta dirección sobre el desempeño del PIMS. El requisito 5.3 E3 exige La alta dirección asigna y comunica responsabilidades y autoridades, incluidas dos específicas. | Falta [SIM-PIMS-03 §2] |
| HAL-2026-005 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que SIM-PIMS-05 detalla el plan de tratamiento y la declaración de aplicabilidad, pero el plan se encuentra pendiente de aprobación y la aceptación de los riesgos residuales por los dueños de riesgo no ha sido formalizada. El requisito 6.1.3 E7 exige Definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "> Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-006 | N | 6.2 | En SIM-PIMS-06 se observó que SIM-PIMS-06_objetivos_de_privacidad_v3.1_2026.md. El requisito 6.2 exige Establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "SIM-PIMS-06_objetivos_de_privacidad_v3.1_2026.md" [SIM-PIMS-06] |
| HAL-2026-007 | N | 7.2 E4 | En SIM-PIMS-07 se observó que SIM-PIMS-07 y SIM-PIMS-31 determinan la competencia, establecen acciones de formación y conservan registros, pero SIM-PIMS-07 §3 contradice la evaluación de la eficacia de esas acciones. El requisito 7.2 E4 exige Determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso" [SIM-PIMS-07 §3] |
| HAL-2026-008 | N | 7.4 | En SIM-PIMS-17 se observó que CI-01. El requisito 7.4 exige Determinar las comunicaciones internas y externas del PIMS. | "CI-01 \ / Política de privacidad y sus cambios \ / Jefa de la OPDP \ / Todo el personal \ / Al aprobarse y en cada cambio \ / Intranet y correo institucional \ / Constancia de publicación" [SIM-PIMS-17 §2] |
| HAL-2026-009 | N | 7.5.2 E3 | En SIM-PIMS-08 se observó que Estado / Borrador — en uso desde marzo de 2026. El requisito 7.5.2 E3 exige Al crear o actualizar documentos, asegurar identificación, formato y aprobación. | "Estado / Borrador — en uso desde marzo de 2026" [SIM-PIMS-08] |
| HAL-2026-010 | N | 7.5.3 | En SIM-PIMS-08 se observó que SIM-PIMS-05 de tratamiento de riesgos y SoA se encuentra en estado "Presentado al CPSI; pendiente de aprobación" y la lista maestra lo registra como "En revisión". El requisito 7.5.3 exige Controlar la información documentada para su disponibilidad y protección. | "los documentos vigentes se consultan en el módulo Gestión Documental del Sistema PIMS-UNSA" [SIM-PIMS-08 §4] |
| HAL-2026-011 | N | 8.1 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales opera sin contrato de encargo firmado (ENC-02 / HAL-2025-001 en SIM-PIMS-23 §2). El requisito 8.1 exige Planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "Ningún proveedor accede a datos personales sin contrato de encargo firmado que incluya los controles del Anexo A aplicables" [SIM-PIMS-23 §5] |
| HAL-2026-012 | N | 8.2 | En SIM-PIMS-04 se observó que SIM-PIMS-04 establece la periodicidad, evaluación ante cambios, aplicación de criterios y conservación de resultados documentados. El requisito 8.2 exige Evaluar los riesgos de privacidad a intervalos planificados o ante cambios significativos. | "Cuando se planifique un tratamiento nuevo o un cambio significativo en uno existente. Después de un incidente de seguridad o privacidad de nivel alto" [SIM-PIMS-04 §2] |
| HAL-2026-013 | N | 8.3 E1 | En SIM-PIMS-05 se observó que el plan de tratamiento se encuentra en estado «Presentado al CPSI; pendiente de aprobación» y las acciones correctivas clave presentan avances parciales (p. ej., R-02 al 40 %, R-03 al 60 %), evidenciando que el plan de tratamiento no ha sido formalmente implementado ni aprobado en su totalidad. El requisito 8.3 E1 exige Implementar el plan de tratamiento de riesgos de privacidad. | Falta [SIM-PIMS-05 §3] |
| HAL-2026-014 | N | 9.1 | En SIM-PIMS-06 se observó que SIM-PIMS-32_medicion_de_indicadores_v3.1_2026.md. El requisito 9.1 exige Determinar qué, cómo y cuándo se mide y evaluar el desempeño del PIMS. | "SIM-PIMS-32_medicion_de_indicadores_v3.1_2026.md" [SIM-PIMS-32] |
| HAL-2026-015 | N | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que SIM-PIMS-12_programa_de_auditoria_interna_v3.1_2026.md. El requisito 9.2.2 exige Planificar y mantener un programa de auditoría con contenidos mínimos. | "Frecuencia, métodos, responsabilidades, requisitos de planificación e informes" [SIM-PIMS-12 §2, §4, §5, §6, §7] |
| HAL-2026-016 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que SIM-PIMS-13 §3 incluye el estado de acciones anteriores, cambios en cuestiones externas e internas, desempeño (no conformidades, seguimiento y medición y resultados de auditoría) y oportunidades de mejora; no obstante, omite la entrada sobre los cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige La revisión por la dirección incluye entradas mínimas. | Falta [SIM-PIMS-13 §3] |
| HAL-2026-017 | N | 9.3.3 | En SIM-PIMS-13 se observó que SIM-PIMS-13_acta_revision_por_la_direccion_v3.1_2026.md. El requisito 9.3.3 exige Los resultados incluyen decisiones de mejora y cambios, documentados. | "SIM-PIMS-13_acta_revision_por_la_direccion_v3.1_2026.md" [SIM-PIMS-13] |
| HAL-2026-018 | N | 10.2 | En SIM-PIMS-14 se observó que SIM-PIMS-14 documenta la reacción, revisión, causas, evaluación de repetición, acciones, cambios y registros de no conformidades, pero la columna "Verificación de eficacia" se encuentra en blanco ("—") para las no conformidades de 2026. El requisito 10.2 exige Ante una no conformidad, reaccionar, analizar causas, actuar y verificar la eficacia. | "Verificación de eficacia \ / —" [SIM-PIMS-14 §2] |
| HAL-2026-019 | N | A.1.2.4 E3 | En RG-01 se observó que SIM-PIMS-09 y SIM-PIMS-24 describen cuándo y cómo se obtiene el consentimiento, pero la prueba sobre registros RG-01 evidencia excepciones (C-017, C-020, C-022, C-024) donde no se adjuntó el formulario firmado exigido. El requisito A.1.2.4 E3 exige Documentar un proceso que permita demostrar si, cuándo y cómo se obtuvo el consentimiento. | "Registrado por teléfono; el formulario firmado no se adjuntó" [RG-01] |
| HAL-2026-020 | N | A.1.2.5 E2 | En RG-01 se observó que Población: 51 consentimientos vigentes de 54 registrados (100 % revisado, no es muestra). Resultado: 4 excepción(es): C-017, C-020, C-022, C-024. El requisito A.1.2.5 E2 exige Obtener y registrar el consentimiento según los procesos documentados. | "Población: 51 consentimientos vigentes de 54 registrados (100 % revisado, no es muestra). Resultado: 4 excepción(es): C-017, C-020, C-022, C-024" [RG-01] |
| HAL-2026-021 | N | A.1.2.6 E1 | En RG-03 se observó que ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación. El requisito A.1.2.6 E1 exige Evaluar la necesidad de una evaluación de impacto en la privacidad siempre que se planifique un tratamiento nuevo o un cambio en uno existente, y realizarla cuando corresponda. | "ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación" [RG-03] |
| HAL-2026-022 | N | A.1.2.7 E2 | En SIM-PIMS-23 se observó que Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado. El requisito A.1.2.7 E2 exige Tener un contrato escrito con cada encargado que utilice y asegurar que esos contratos aborden la implementación de los controles apropiados del Anexo A (ver Tabla A.2). | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-023 | N | A.1.3.2 | En SIM-PIMS-33 se observó que Tratar datos con consentimiento u otra base legal; informar al titular; atender derechos ARCO \ / Ley N.° 29733, Ley de Protección de Datos Personales \ / A.1.2.3–A.1.2.5, A.1.3.x \ / Jefa de la OPDP \ / RAT (SIM-PIMS-09), avisos (SIM-PIMS-24), consentimientos (SIM-PIMS-21), ARCO-P (SIM-PIMS-10 y 25). El requisito A.1.3.2 exige Determinar y documentar las obligaciones legales, regulatorias y de negocio con los titulares, y ofrecer los medios para cumplirlas. | "Tratar datos con consentimiento u otra base legal; informar al titular; atender derechos ARCO \ / Ley N.° 29733, Ley de Protección de Datos Personales \ / A.1.2.3–A.1.2.5, A.1.3.x \ / Jefa de la OPDP \ / RAT (SIM-PIMS-09), avisos (SIM-PIMS-24), consentimientos (SIM-PIMS-21), ARCO-P (SIM-PIMS-10 y 25)" [SIM-PIMS-33 §2] |
| HAL-2026-024 | N | A.1.3.3 | En SIM-PIMS-24 se observó que Identidad y contacto del responsable. Finalidad. Base legal. Destinatarios y transferencias. Plazo de conservación. Derechos ARCO-P y cómo ejercerlos. Consecuencias de no dar los datos.. El requisito A.1.3.3 exige Determinar y documentar qué información se entrega a los titulares y en qué momento. | "Identidad y contacto del responsable. Finalidad. Base legal. Destinatarios y transferencias. Plazo de conservación. Derechos ARCO-P y cómo ejercerlos. Consecuencias de no dar los datos." [SIM-PIMS-24 §2] |
| HAL-2026-025 | N | A.1.3.9 E1 | En RG-08 se observó que El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia). El requisito A.1.3.9 E1 exige Poder entregar al titular una copia de sus datos cuando la solicite. | "El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-026 | N | A.1.4.9 | En SIM-PIMS-26 se observó que / ACT-INF-003 / RAT-03 / Historias clínicas y fichas socioeconómicas / 3 años después del egreso / Destrucción certificada (papel) y borrado seguro. El requisito A.1.4.9 exige Tener políticas, procedimientos o mecanismos documentados para la eliminación. | " / ACT-INF-003 / RAT-03 / Historias clínicas y fichas socioeconómicas / 3 años después del egreso / Destrucción certificada (papel) y borrado seguro" [SIM-PIMS-26 §2] |
| HAL-2026-027 | N | A.1.5.2 E1 | En RG-06 se observó que Pendiente de documentar. El requisito A.1.5.2 E1 exige Identificar y documentar la base para transferencias entre jurisdicciones. | "Pendiente de documentar" [RG-06] |
| HAL-2026-028 | N | A.3.7 | En SIM-PIMS-29 se observó que / R-05 / ACT-INF-002 Sistema académico (matrícula y registro) / Interceptación o envío equivocado / Listas enviadas como adjuntos sin cifrar / Decanos / 2 / 4 / Alto (8) / Correo institucional con TLS /. El requisito A.3.7 exige Tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información con datos personales, interna y externa. | " / R-05 / ACT-INF-002 Sistema académico (matrícula y registro) / Interceptación o envío equivocado / Listas enviadas como adjuntos sin cifrar / Decanos / 2 / 4 / Alto (8) / Correo institucional con TLS" [SIM-PIMS-29 §3] |
| HAL-2026-029 | N | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que Actualización por el reglamento vigente (HAL-2025-002). Adecuación a ISO/IEC 27701:2025.. El requisito DS016-2024 (seguimiento de HAL-2025-002) exige Verificación de HAL-2025-002 (O, AUD-2025-001, requisito DS016-2024 de Ley N.° 29733): El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. | "Actualización por el reglamento vigente (HAL-2025-002). Adecuación a ISO/IEC 27701:2025." [SIM-PIMS-11 §Historial de cambios] |
| HAL-2026-030 | O | 9.2.1 | En SIM-PIMS-12 se observó que Frecuencia: una auditoría interna completa al año; auditorías adicionales tras incidentes de severidad alta o cambios importantes.. El requisito 9.2.1 exige Realizar auditorías internas a intervalos planificados. | "Frecuencia: una auditoría interna completa al año; auditorías adicionales tras incidentes de severidad alta o cambios importantes." [SIM-PIMS-12 §2] |
| HAL-2026-031 | O | 9.3.1 | En SIM-PIMS-13 se observó que Es la primera revisión por la dirección de 2026; la anterior se realizó el 2025-12-15 y la siguiente se realizará en diciembre de 2026. El requisito 9.3.1 exige La alta dirección revisa el PIMS a intervalos planificados. | "Es la primera revisión por la dirección de 2026; la anterior se realizó el 2025-12-15 y la siguiente se realizará en diciembre de 2026" [SIM-PIMS-13 §2] |
| HAL-2026-032 | O | A.1.3.4 | En SIM-PIMS-24 se observó que 1. Identidad y contacto del responsable.. El requisito A.1.3.4 exige Dar a los titulares información clara y fácilmente accesible que identifique al responsable y describa el tratamiento. | "1. Identidad y contacto del responsable." [SIM-PIMS-24 §2] |
| HAL-2026-033 | O | A.1.3.5 | En RG-02 se observó que / C-030 / Empleabilidad / 2025-05-05 / Retiro solicitado por el titular desde el portal. El requisito A.1.3.5 exige Ofrecer un mecanismo para modificar o retirar el consentimiento. | " / C-030 / Empleabilidad / 2025-05-05 / Retiro solicitado por el titular desde el portal" [RG-02] |
| HAL-2026-034 | O | A.1.4.4 E2 | En SIM-PIMS-02 se observó que los datos se mantienen exactos y actualizados.. El requisito A.1.4.4 E2 exige Asegurar y documentar que los datos sean exactos, completos y actualizados durante su ciclo de vida. | "los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-035 | O | A.1.4.8 | En SIM-PIMS-26 se observó que / ACT-INF-001 / Base de datos de postulantes / 5 años después del proceso /. El requisito A.1.4.8 exige No conservar los datos más tiempo del necesario para la finalidad. | " / ACT-INF-001 / Base de datos de postulantes / 5 años después del proceso" [SIM-PIMS-26 §2] |
| HAL-2026-036 | O | A.1.4.10 | En SIM-PIMS-29 se observó que / R-05 / ACT-INF-002 Sistema académico (matrícula y registro) / Interceptación o envío equivocado / Listas enviadas como adjuntos sin cifrar / Decanos / 2 / 4 / Alto (8) / Correo institucional con TLS /. El requisito A.1.4.10 exige Aplicar controles a la transmisión por redes para que los datos lleguen a su destino previsto. | " / R-05 / ACT-INF-002 Sistema académico (matrícula y registro) / Interceptación o envío equivocado / Listas enviadas como adjuntos sin cifrar / Decanos / 2 / 4 / Alto (8) / Correo institucional con TLS" [SIM-PIMS-29 §3] |
| HAL-2026-037 | O | A.2.4.3 E2 | En SIM-PIMS-23 se observó que Devolver resultados y borrar en 30 días. El requisito A.2.4.3 E2 exige Poder devolver, transferir o eliminar los datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] |
| HAL-2026-038 | O | A.2.5.2 E2, E3 | En SIM-PIMS-09 se observó que Sí: servidores del proveedor en el extranjero. El requisito A.2.5.2 E2, E3 exige Informar a tiempo al cliente la base de las transferencias entre jurisdicciones y sus cambios previstos, para que pueda oponerse o terminar el contrato. | "Sí: servidores del proveedor en el extranjero" [SIM-PIMS-09 §2] |
| HAL-2026-039 | O | A.3.4 | En SIM-PIMS-03 se observó que Aprobado por / Rectorado — Resolución Rectoral simulada N.° 0131-2026-R. El requisito A.3.4 exige Definir y asignar roles y responsabilidades de seguridad sobre el tratamiento de datos. | "Aprobado por / Rectorado — Resolución Rectoral simulada N.° 0131-2026-R" [SIM-PIMS-03 § Encabezado] |
| HAL-2026-040 | O | A.3.6 E1 | En SIM-PIMS-08 se observó que cada documento lleva un encabezado con código (SIM-PIMS-NN), título, versión, fecha, autor, revisor y aprobador, y una tabla de historial de cambios.. El requisito A.3.6 E1 exige Etiquetar la información con procedimientos acordes al esquema de clasificación. | "cada documento lleva un encabezado con código (SIM-PIMS-NN), título, versión, fecha, autor, revisor y aprobador, y una tabla de historial de cambios." [SIM-PIMS-08 §3.1] |
| HAL-2026-041 | O | A.3.11 | En SIM-PIMS-11 se observó que Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales (controles A.3.11 y A.3.12 de ISO/IEC 27701:2025).. El requisito A.3.11 exige Planificar la gestión de incidentes definiendo, estableciendo y comunicando procesos, roles y responsabilidades. | "Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales (controles A.3.11 y A.3.12 de ISO/IEC 27701:2025)." [SIM-PIMS-11 §1] |
| HAL-2026-042 | O | A.3.17 | En SIM-PIMS-07 se observó que Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones, según las cláusulas 7.2 y 7.3 de ISO/IEC 27701:2025.. El requisito A.3.17 exige Dar al personal y partes pertinentes concienciación, formación y actualizaciones de seguridad según su función. | "Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones, según las cláusulas 7.2 y 7.3 de ISO/IEC 27701:2025." [SIM-PIMS-07 §1] |
| HAL-2026-043 | O | A.3.23 E2 | En SIM-PIMS-05 se observó que A.3.23 Autenticación segura (doble factor). El requisito A.3.23 E2 exige Implementar tecnologías y procedimientos de autenticación segura según las restricciones de acceso. | "A.3.23 Autenticación segura (doble factor)" [SIM-PIMS-05 §3] |
| HAL-2026-044 | O | A.3.24 E2 | En SIM-PIMS-08 se observó que copia de seguridad diaria. El requisito A.3.24 E2 exige Mantener y probar con regularidad copias de seguridad de los datos y sistemas. | "copia de seguridad diaria" [SIM-PIMS-08 §4] |
| HAL-2026-045 | O | A.3.25 E3 | En SIM-PIMS-08 se observó que bitácora de seguridad de la plataforma. El requisito A.3.25 E3 exige Generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | "bitácora de seguridad de la plataforma" [SIM-PIMS-08 §4] |
| HAL-2026-046 | O | A.3.26 E2 | En SIM-PIMS-05 se observó que / R-05 / Envío de listas de notas por correo sin cifrar / Alto (8) / Mitigar / A.1.4.10 Controles de transmisión, A.3.26 Criptografía / Jefe de la OTI / 2026-10-31 / 75 %. El requisito A.3.26 E2 exige Definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | " / R-05 / Envío de listas de notas por correo sin cifrar / Alto (8) / Mitigar / A.1.4.10 Controles de transmisión, A.3.26 Criptografía / Jefe de la OTI / 2026-10-31 / 75 %" [SIM-PIMS-05 §3] |
| HAL-2026-047 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En core_auditactionplan se observó que Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02).. El requisito A.7.4.9 (seguimiento de HAL-2025-E02) exige Verificación de HAL-2025-E02: Se envían listas de notas con datos personales por correo sin cifrar. | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). |
| HAL-2026-048 | M | A.1.3.11 E2 | En SIM-PIMS-05 se observó que La Universidad no toma decisiones basadas únicamente en tratamiento automatizado; la admisión incluye revisión humana de resultados. El requisito A.1.3.11 E2 exige Identificar las obligaciones derivadas de decisiones basadas solo en tratamiento automatizado y demostrar cómo se atienden. | "La Universidad no toma decisiones basadas únicamente en tratamiento automatizado; la admisión incluye revisión humana de resultados" [SIM-PIMS-05 §5] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Comprobar que el documento cuente con evidencia verificable en la plataforma. |
| HAL-2026-002 | Actualizar la política de privacidad reincorporando el compromiso de mejora continua. | Consejo Universitario | 2027-01-19 | Verificar la nueva versión de SIM-PIMS-02 para comprobar la inclusión del compromiso. |
| HAL-2026-003 | Modificar el texto de la política de privacidad en su sección 4. | Jefa de la OPDP | 2027-01-19 | Verificar la revisión y aprobación de la política actualizada. |
| HAL-2026-004 | Modificar SIM-PIMS-03 para incluir explícitamente la obligación de informar sobre el desempeño a la alta dirección. | Jefa de la OPDP | 2027-01-19 | Revisar la descripción actualizada del rol en SIM-PIMS-03. |
| HAL-2026-005 | Gestionar la aprobación formal del plan de tratamiento y la aceptación de riesgos residuales en el CPSI. | Jefa de la OPDP | 2027-01-19 | Verificar el acta de aprobación del CPSI y las firmas correspondientes. |
| HAL-2026-006 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Comprobar la existencia y registro formal de los elementos observados. |
| HAL-2026-007 | Actualizar el procedimiento de capacitación para incluir evaluaciones de eficacia obligatorias. | Jefe de la Unidad de Recursos Humanos | 2027-01-19 | Verificar la aplicación de evaluaciones en los registros de capacitación posteriores. |
| HAL-2026-008 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar las constancias de publicación correspondientes. |
| HAL-2026-009 | Concluir la revisión y obtener la firma de aprobación de SIM-PIMS-08. | Jefa de la OPDP | 2027-01-19 | Verificar que el documento conste como aprobado en la lista maestra. |
| HAL-2026-010 | Gestionar la aprobación final en el CPSI del documento SIM-PIMS-05. | Jefa de la OPDP | 2027-01-19 | Verificar la actualización del estado a vigente en el gestor documental. |
| HAL-2026-011 | Culminar la tramitación y suscripción del contrato de encargo con el proveedor ENC-02. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la suscripción y registro del contrato en el sistema. |
| HAL-2026-012 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar la existencia de registros de evaluación ante modificaciones. |
| HAL-2026-013 | Monitorear el avance de las mitigaciones de riesgos y formalizar su aprobación. | Jefa de la OPDP | 2027-01-19 | Verificar la culminación de las acciones del plan de tratamiento en el próximo periodo. |
| HAL-2026-014 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Comprobar la accesibilidad de los registros de medición documentados. |
| HAL-2026-015 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar la integridad del programa de auditoría aprobado. |
| HAL-2026-016 | Actualizar la pauta de la revisión por la dirección para contemplar las necesidades y expectativas de las partes interesadas. | Secretaría del CPSI | 2027-01-19 | Revisar la inclusión de este apartado en el próximo acta de revisión por la dirección. |
| HAL-2026-017 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar el registro y disponibilidad del acta aprobada. |
| HAL-2026-018 | Establecer la verificación formal de la eficacia de las acciones correctivas aplicadas a NC-2026-01 y NC-2026-02. | Jefa de la OPDP | 2027-01-19 | Verificar que el registro contenga el resultado de la eficacia evaluada. |
| HAL-2026-019 | Implementar un control estricto para asegurar que todo consentimiento telefónico o presencial cuente con su respaldo físico o digital firmado. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Revisar una muestra posterior de registros para comprobar la adjunción de formularios. |
| HAL-2026-020 | Revisar los expedientes de bienestar para adjuntar el consentimiento firmado de los casos afectados. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar en el registro RG-01 la subsanación de las excepciones. |
| HAL-2026-021 | Elaborar y aprobar la Evaluación de Impacto en la Privacidad (EIPD) para el activo ACT-SRV-003. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar la aprobación de la EIPD y su registro en la plataforma. |
| HAL-2026-022 | Finalizar la negociación y firma de la adenda contractual de encargo con el proveedor ENC-02. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la existencia del contrato firmado en el registro de encargados. |
| HAL-2026-023 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Verificar la vigencia y accesibilidad de los medios documentados. |
| HAL-2026-024 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Comprobar la disponibilidad de los avisos en los puntos de recogida. |
| HAL-2026-025 | Modificar el protocolo de respuesta a solicitudes de acceso para asegurar la entrega efectiva de copias de los datos cuando se requiera. | Jefa de la OPDP | 2027-01-19 | Verificar en futuros registros ARCO la correcta entrega de copias de datos. |
| HAL-2026-026 | Causa por determinar con el dueño del proceso | Por designar | 2027-01-19 | Revisar las actas de eliminación emitidas. |
| HAL-2026-027 | Establecer y documentar la base de la transferencia transfronteriza en coordinación con Asesoría Jurídica. | Jefa de la Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la actualización del registro RG-06 sin pendientes. |
| HAL-2026-028 | Implementar las directrices técnicas de transmisión segura para evitar el envío de datos sin cifrar. | Jefe de la OTI | 2027-01-19 | Verificar la reducción de incidentes por envío de correos sin cifrar. |
| HAL-2026-029 | Modificar el texto de SIM-PIMS-11 para incorporar los criterios y plazos exactos de notificación exigidos por el D.S. N.° 016-2024-JUS. | Jefa de la OPDP | 2027-01-19 | Verificar la nueva versión aprobada de SIM-PIMS-11. |
| HAL-2026-030 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Comprobar la ejecución oportuna de la auditoría interna anual. |
| HAL-2026-031 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar la realización de la revisión de diciembre de 2026. |
| HAL-2026-032 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar el acceso público a la información de los avisos. |
| HAL-2026-033 | Actualizar la política o procedimiento para detallar un canal directo de modificación y retiro de consentimiento. | Jefa de la OPDP | 2027-02-18 | Verificar la inclusión del mecanismo en la documentación del PIMS. |
| HAL-2026-034 | Actualizar SIM-PIMS-09 para documentar los mecanismos de actualización y control de exactitud de los datos. | Jefa de la OPDP | 2027-02-18 | Verificar la actualización del documento SIM-PIMS-09. |
| HAL-2026-035 | Actualizar SIM-PIMS-26 definiendo el plazo de conservación aplicable al activo ACT-INF-005. | Jefa de la OPDP | 2027-02-18 | Verificar la completitud de la tabla de conservación documentada. |
| HAL-2026-036 | Aplicar de forma obligatoria carpetas compartidas cifradas y protocolos de envío seguro. | Jefe de la OTI | 2027-02-18 | Verificar la implementación de la regla de envío seguro. |
| HAL-2026-037 | Incorporar la política de disposición de datos en la documentación accesible a las instituciones en convenio. | Director del Centro de Idiomas | 2027-02-18 | Verificar la disponibilidad de la política para los clientes. |
| HAL-2026-038 | Actualizar los convenios y procedimientos para incluir avisos de cambios en transferencias y derechos de oposición. | Director del Centro de Idiomas | 2027-02-18 | Verificar la inclusión de las cláusulas de notificación en los convenios. |
| HAL-2026-039 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar la vigencia de la resolución de asignación de roles. |
| HAL-2026-040 | Ampliar el procedimiento de control documental para incluir reglas de etiquetado de información personal. | Jefa de la OPDP | 2027-02-18 | Verificar la aprobación del procedimiento de etiquetado. |
| HAL-2026-041 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar el registro y atención de incidentes en la plataforma. |
| HAL-2026-042 | Causa por determinar con el dueño del proceso | Por designar | 2027-02-18 | Verificar el cumplimiento de las metas del programa de capacitación. |
| HAL-2026-043 | Diseñar e implementar un procedimiento integral de autenticación segura para todos los accesos con datos sensibles. | Jefe de la OTI | 2027-02-18 | Verificar la ampliación de la autenticación de doble factor en los sistemas. |
| HAL-2026-044 | Establecer un registro de pruebas de restauración para las copias de seguridad diarias de la OTI. | Jefe de la OTI | 2027-02-18 | Verificar la existencia de actas o registros de pruebas de restauración. |
| HAL-2026-045 | Establecer revisiones periódicas documentadas de los registros de actividad y excepciones en la plataforma. | Jefe de la OTI | 2027-02-18 | Verificar la existencia de informes de análisis de bitácoras. |
| HAL-2026-046 | Documentar las reglas de uso de criptografía y los procedimientos de gestión de claves en la OTI. | Jefe de la OTI | 2027-02-18 | Verificar la aprobación de la directiva criptográfica. |
| HAL-2026-047 | Completar la implementación de las reglas de envío seguro y cifrado de notas para cerrar el hallazgo HAL-2025-E02. | Jefe de la OTI | 2027-02-18 | Verificar la ejecución total de la acción y su cierre formal en el registro. |
| HAL-2026-048 | Formalizar la declaración de procesos para certificar la existencia de supervisión humana constante. | Jefa de la OPDP | 2027-03-20 | Verificar la documentación complementaria sobre revisión humana. |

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

La auditoría interna AUD-2026-001 verificó la conformidad del Sistema de Gestión de Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa (UNSA) con la norma ISO/IEC 27701:2025, abarcando los procesos críticos de admisión, matrícula, bienestar universitario, gestión de personal, investigación, bolsa de trabajo y exámenes del Centro de Idiomas, mediante revisión documental y pruebas sobre registros. Del total de 108 requisitos verificados, se determinaron 41 conformidades, 28 no conformidades (incluyendo la reapertura de hallazgos previos), 17 oportunidades de mejora, 1 no conformidad menor y 19 requisitos sin evidencia. Los temas más críticos detectados corresponden a brechas en la formalización de la política de privacidad y tratamiento de riesgos, debilidades en el control de la información documentada, deficiencias en la gestión de contratos con encargados (proveedores) y la necesidad de asegurar la eficacia de las acciones correctivas y de mejora continua.

## Conclusiones

- **Conformidad general del PIMS:** Con base en la evidencia documental revisada, el PIMS de la UNSA muestra un nivel de implementación operativo avanzado; sin embargo, no cumple plenamente con todos los criterios de auditoría de la norma ISO/IEC 27701:2025, evidenciado por la existencia de 28 no conformidades (como las relativas al liderazgo y compromiso en SIM-PIMS-02 reflejadas en HAL-2026-002 y HAL-2026-003, y las deficiencias en la aprobación del plan de tratamiento en HAL-2026-005 y HAL-2026-013).
- **Implementación y mantenimiento eficaz:** El sistema no se mantiene de manera plenamente eficaz en todos sus procesos, dado que persisten fallas recurrentes de periodos anteriores que han sido reabiertas —tales como el tratamiento de incidentes (HAL-2026-029 / HAL-2025-002) y la falta de verificación de eficacia en acciones correctivas (HAL-2026-018)—, además de deficiencias documentadas en la obtención y registro de consentimientos (HAL-2026-019 y HAL-2026-020).
- **Compromisos de la dirección y mejora continua:** La alta dirección ha establecido estructuras y directrices generales, pero se identificaron omisiones críticas en los compromisos explícitos de mejora continua dentro de la política de privacidad (HAL-2026-003) y en las entradas requeridas para la revisión por la dirección (HAL-2026-016), lo que limita la capacidad de autoevaluación y adaptación del sistema.

## Limitaciones

- **Requisitos sin evidencia:** Se identificaron 19 requisitos del marco de referencia (A.1.2.9, A.2.2.4, A.2.2.5, A.2.2.6, A.2.5.4, A.2.5.5, A.2.5.6, A.2.5.9, A.3.9, A.3.18, A.3.19, A.3.20, A.3.21, A.3.22, A.3.27, A.3.28, A.3.29, A.3.30 y A.3.31) para los cuales no se aportó documentación ni registros que permitieran evaluar su cumplimiento.
- **Alcance metodológico:** La auditoría se basó exclusivamente en la revisión documental y en pruebas sobre los registros de la base de datos institucional (BD-PIMS-UNSA, corte 2026-10-15); no se realizaron entrevistas ni muestreos en campo con el personal operativo de las dependencias auditadas.
- **Naturaleza de los resultados:** Los hallazgos, conteos y conclusiones presentados han sido generados y propuestos por un agente de inteligencia artificial (AEA-PIMS) en el marco de una simulación y deben ser rigurosamente revisados, validados y ratificados por el equipo auditor interno competente antes de su formalización definitiva.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 204 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 16 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
