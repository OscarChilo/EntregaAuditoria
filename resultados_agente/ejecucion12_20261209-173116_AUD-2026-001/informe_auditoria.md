# Informe de auditoría interna del PIMS — AUD-2026-001

> **Borrador generado por el agente de evidencias y auditoría.** Debe revisarlo y aprobarlo el auditor líder. Verificación automática: 237 observaciones (ver `verificacion.md`).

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
| Conformes | 33 |
| Ítems con resultado N / O / M | 24 / 33 / 1 |
| Sin evidencia suficiente | 15 |
| Hallazgos redactados N / O / M | 25 / 35 / 1 |
| Hallazgos anteriores verificados (eficaz / no eficaz / en plazo) | 5 (0 / 4 / 1) |
| Hallazgos que reabren uno anterior | 4 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Auditoría | Clasif. | Resultado | Evidencia | Origen |
|---|---|---|---|---|---|
| HAL-2025-001 | AUD-2025-001 | N | [EN PLAZO] | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría, 2026-11-20); core_auditactionplan del HAL-2025-001. | regla del programa |
| HAL-2025-002 | AUD-2025-001 | O | [NO EFICAZ] | SIM-PIMS-11 §1 y §Historial de cambios reflejan la actualización del procedimiento de incidentes con el reglamento vigente. | SK-02 (O) |
| HAL-2025-003 | AUD-2025-001 | M | [NO EFICAZ] | SIM-PIMS-12 asigna como auditor líder a la Jefa de la OPDP para la auditoría interna AUD-2026-001, lo cual contradice la independencia exigida respecto a la OPDP. | SK-02 (N) |
| HAL-2025-E01 | AUD-2025-002 | O | [NO EFICAZ] | SIM-PIMS-05 §5 e historial de cambios documentan la declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025. | SK-02 (N) |
| HAL-2025-E02 | AUD-2025-002 | O | [NO EFICAZ] | Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02). | regla del programa |

## 5. Hallazgos

| N.° | Clasificación | Requisitos | Descripción | Evidencia |
|---|---|---|---|---|
| HAL-2026-001 | N | 4.3 | En SIM-PIMS-01 se observó que determina los límites y la aplicabilidad del PIMS. El requisito 4.3 exige determinar los límites y la aplicabilidad del PIMS. | "Incluye el tratamiento de datos personales en los siguientes procesos: 1. Admisión (postulantes). 2. Matrícula y registro académico... 3. Bienestar universitario... 4. Gestión de personal docente y administrativo. 5. Gestión de la investigación... 6. Bolsa de trabajo y seguimiento de egresados. 7. Exámenes del Centro de Idiomas..." [SIM-PIMS-01 §6] |
| HAL-2026-002 | N | 5.2 E4 | En SIM-PIMS-02 se observó que el texto vigente omite el compromiso de mejora continua del PIMS. El requisito 5.2 E4 exige que la alta dirección establezca una política de privacidad con contenidos mínimos y la difunda. | "Fijar objetivos de privacidad anuales, coherentes con esta política, que se aprueban en el Comité de Privacidad y Seguridad de la Información (CPSI) y se publican en SIM-PIMS-06." [SIM-PIMS-02 §4] |
| HAL-2026-003 | N | 6.1.3 E7 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos y la aceptación de los riesgos residuales por los dueños de riesgo se encuentran pendientes de aprobación. El requisito 6.1.3 E7 exige definir y aplicar un proceso de tratamiento de riesgos de privacidad, con declaración de aplicabilidad y plan aprobado. | "Nota de la OPDP: el plan se presentó al CPSI el 2026-07-20. La firma de los dueños de riesgo y la aceptación del riesgo residual se programaron para la siguiente sesión del comité." [SIM-PIMS-05 §6] |
| HAL-2026-004 | N | 7.1 | En SIM-PIMS-01 y SIM-PIMS-02 se observó que se determinan los recursos presupuestales pero faltan elementos de evidencia verificable. El requisito 7.1 exige determinar y proporcionar los recursos para el PIMS. | "Presupuesto anual asignado al PIMS: S/ 180 000 (simulado)" [SIM-PIMS-01 §3] |
| HAL-2026-005 | N | 7.2 | En SIM-PIMS-07 se observó que no se evalúa si la capacitación mejoró el desempeño más allá de la asistencia completa. El requisito 7.2 exige determinar y asegurar la competencia del personal que influye en el desempeño de privacidad. | "En 2026 no se toman exámenes ni se evalúa después si la capacitación mejoró el desempeño: se considera suficiente la asistencia completa al curso." [SIM-PIMS-07 §3] |
| HAL-2026-006 | N | 7.5.2 E3 | En SIM-PIMS-08 se observó que el propio documento de procedimiento se encuentra en estado de borrador sin revisión ni aprobación formal. El requisito 7.5.2 E3 exige que al crear o actualizar documentos, se asegure identificación, formato y aprobación. | "SIM-PIMS-08 / Versión: 3.1 (borrador) · Revisado por: — · Aprobado por: — (pendiente de firma) · Estado: Borrador — en uso desde marzo de 2026" [SIM-PIMS-08 §Encabezado] |
| HAL-2026-007 | N | 7.5.3 | En SIM-PIMS-08 se observó que los controles de información documentada se describen en un procedimiento que se mantiene en estado borrador. El requisito 7.5.3 exige controlar la información documentada para su disponibilidad y protección. | "SIM-PIMS-08 §4 / disponibilidad: los documentos vigentes se consultan en el módulo Gestión Documental del Sistema PIMS-UNSA" [SIM-PIMS-08 §4] |
| HAL-2026-008 | N | 8.1 | En SIM-PIMS-05 se observó que el plan de tratamiento de riesgos y la SoA se encuentran presentados al CPSI pero pendientes de aprobación. El requisito 8.1 exige planificar, implementar y controlar los procesos del PIMS y las acciones de la cláusula 6. | "SIM-PIMS-05 §3 / Controles seleccionados... Responsable / Plazo / Avance al 2026-10-15" [SIM-PIMS-05 §3] |
| HAL-2026-009 | N | 8.3 | En SIM-PIMS-05 se observó que el plan de tratamiento documenta los avances pero se mantiene pendiente de aprobación formal. El requisito 8.3 exige implementar el plan de tratamiento de riesgos de privacidad. | "SIM-PIMS-05 §3 / Avance al 2026-10-15" [SIM-PIMS-05 §3] |
| HAL-2026-010 | N | 9.2.2 (reabre HAL-2025-003) | En SIM-PIMS-12 se observó que se establece un programa de auditoría completo pero faltan evidencias específicas de algunos elementos en la práctica operativa. El requisito 9.2.2 exige planificar y mantener un programa de auditoría con contenidos mínimos. | "Frecuencia, métodos, responsabilidades, requisitos de planificación e informes" [SIM-PIMS-12 §2-6] |
| HAL-2026-011 | N | 9.3.2 E3 | En SIM-PIMS-13 se observó que el acta de revisión omite la revisión de cambios en las necesidades y expectativas de las partes interesadas. El requisito 9.3.2 E3 exige que la revisión por la dirección incluya entradas mínimas. | "Los acuerdos AC-2025-01 a AC-2025-03 de la revisión del 2025-12-15 se cumplieron." [SIM-PIMS-13 §3.1] |
| HAL-2026-012 | N | 10.2 E6 | En SIM-PIMS-14 se observó que no se registra la verificación de eficacia de las acciones correctivas cerradas. El requisito 10.2 E6 exige que ante una no conformidad, se reaccione, analice causas, actúe y verifique la eficacia. | "Cuentas del personal sin doble factor de autenticación" [SIM-PIMS-14 §2] |
| HAL-2026-013 | N | A.1.2.5 E2 | En RG-01 se observó que existen registros de consentimiento sin la evidencia física o digital requerida. El requisito A.1.2.5 E2 exige obtener y registrar el consentimiento según los procesos documentados. | "Resultado: 4 excepción(es): C-017, C-020, C-022, C-024" [RG-01] |
| HAL-2026-014 | N | A.1.2.6 E1 | En RG-03 se observó que el activo ACT-SRV-003 de telepsicología no cuenta con EIPD a pesar de tratar datos sensibles. El requisito A.1.2.6 E1 exige evaluar la necesidad de una EIPD siempre que se planifique un tratamiento nuevo o un cambio. | "ACT-SRV-003 / Telepsicología (videoconsultas y fichas en línea) / Sí / — / — / — / — / sin evaluación" [RG-03] |
| HAL-2026-015 | N | A.1.2.7 E2 | En SIM-PIMS-23 se observó que el proveedor de aulas virtuales (ENC-02) opera sin un contrato de encargo firmado. El requisito A.1.2.7 E2 exige tener un contrato escrito con cada encargado que utilice y asegurar que aborden controles del Anexo A. | "Contrato de encargo en trámite (HAL-2025-001, plazo 2026-11-30, avance 60 %) / Sin contrato de encargo firmado" [SIM-PIMS-23 §2] |
| HAL-2026-016 | N | A.1.3.3 | En SIM-PIMS-24 se observó que se documenta el aviso de privacidad pero faltan elementos de evidencia verificable en su detalle. El requisito A.1.3.3 exige determinar y documentar qué información se entrega a los titulares y en qué momento. | " / 1. Identidad y contacto del responsable. · 2. Finalidad. · 3. Base legal. · 4. Destinatarios y transferencias. · 5. Plazo de conservación. · 6. Derechos ARCO-P y cómo ejercerlos. · 7. Consecuencias de no dar los datos." [SIM-PIMS-24 §2] |
| HAL-2026-017 | N | A.1.3.4 | En SIM-PIMS-24 se observó que se identifica al responsable y describe el tratamiento pero faltan evidencias de ciertos elementos específicos. El requisito A.1.3.4 exige dar a los titulares información clara y accesible que identifique al responsable y describa el tratamiento. | " / 1. Identidad y contacto del responsable." [SIM-PIMS-24 §2] |
| HAL-2026-018 | N | A.1.3.9 E1 | En RG-08 se observó que ante solicitudes de acceso, la organización informa el tratamiento pero incumple con la entrega de la copia solicitada. El requisito A.1.3.9 E1 exige poder entregar al titular una copia de sus datos cuando la solicite. | "El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia)" [RG-08] |
| HAL-2026-019 | N | A.1.3.10 | En SIM-PIMS-10 se observó que se definen canales y requisitos pero requiere mayor evidencia de ciertos elementos documentales. El requisito A.1.3.10 exige definir y documentar políticas y procedimientos para atender solicitudes legítimas de los titulares. | "Formulario público ARCO-P de la mesa de partes digital de la plataforma PIMS (no requiere cuenta)." [SIM-PIMS-10 §2] |
| HAL-2026-020 | N | A.1.4.8 E2 | En SIM-PIMS-26 y RG-05 se observó que el activo ACT-INF-005 no tiene definido un plazo de conservación en la tabla. El requisito A.1.4.8 E2 exige no conservar los datos más tiempo del necesario para la finalidad. | " / ACT-INF-005 / RAT-06 / Base de egresados y bolsa de trabajo / — / — / " [SIM-PIMS-26 §2] |
| HAL-2026-021 | N | A.1.5.2 E1 | En RG-06 se observó que la base legal para el flujo transfronterizo de la plataforma de aulas virtuales se encuentra pendiente de documentar. El requisito A.1.5.2 E1 exige identificar y documentar la base para transferencias entre jurisdicciones. | "Plataforma de aulas virtuales en la nube / Estados Unidos (simulado) / Proveedor de la plataforma (encargado) / Pendiente de documentar" [RG-06] |
| HAL-2026-022 | N | A.3.10 | En SIM-PIMS-05 se observó que existen proveedores de servicios en la nube que operan sin el contrato o acuerdo de encargo firmado en su totalidad. El requisito A.3.10 exige establecer y acordar con cada proveedor los requisitos de seguridad según el tipo de relación. | "A.1.2.7 Contratos con encargados, A.3.10 Seguridad en acuerdos con proveedores" [SIM-PIMS-05 §3] |
| HAL-2026-023 | N | A.3.13 | En SIM-PIMS-33 se observó que se documenta el listado de requisitos legales pero requiere mayor detalle en su enfoque operativo. El requisito A.3.13 exige documentar y mantener actualizados los requisitos legales, regulatorios y contractuales de seguridad. | "Cómo se cumple / RAT (SIM-PIMS-09), avisos (SIM-PIMS-24), consentimientos (SIM-PIMS-21), ARCO-P (SIM-PIMS-10 y 25)" [SIM-PIMS-33 §2] |
| HAL-2026-024 | N | A.3.24 E2 | En SIM-PIMS-05 se observó que el documento omite demostrar las pruebas regulares de las copias de seguridad. El requisito A.3.24 E2 exige mantener y probar con regularidad copias de seguridad de los datos y sistemas. | "Respaldo diario" [SIM-PIMS-29 §3] |
| HAL-2026-025 | N | P-6.1.3.d (seguimiento de HAL-2025-E01) (reabre HAL-2025-E01) | En SIM-PIMS-05 se observó que se ha cumplido con elaborar la declaración de aplicabilidad con los 78 controles del Anexo A. El requisito P-6.1.3.d exige mantener actualizada la declaración de aplicabilidad. | "Declaración de aplicabilidad con los 78 controles del Anexo A de ISO/IEC 27701:2025 (HAL-2025-E01)." [SIM-PIMS-05 §Historial de cambios] |
| HAL-2026-026 | O | 6.2 | En SIM-PIMS-06 se observó que se establecen objetivos coherentes y medibles pero faltan evidencias de ciertos elementos complementarios. El requisito 6.2 exige establecer objetivos de privacidad con características mínimas y planificar cómo lograrlos. | "Establecer los objetivos de privacidad del año 2026, coherentes con la política de privacidad (SIM-PIMS-02)" [SIM-PIMS-06 §1] |
| HAL-2026-027 | O | 8.2 | En SIM-PIMS-04 se observó que se establecen las evaluaciones a intervalos planificados pero requiere mayor evidencia documental complementaria. El requisito 8.2 exige evaluar los riesgos de privacidad a intervalos planificados o ante cambios significativos. | "Una vez al año, en el periodo de riesgos definido en la plataforma PIMS (periodo 2026: abril a junio)" [SIM-PIMS-04 §2] |
| HAL-2026-028 | O | 9.1 | En SIM-PIMS-32 se observó que se determinan las mediciones y se evalúa el desempeño pero requiere mayor detalle documental complementario. El requisito 9.1 exige determinar qué, cómo y cuándo se mide y evaluar el desempeño del PIMS. | "OBJ-1 OBJ-2 OBJ-3 OBJ-4" [SIM-PIMS-06 §2] |
| HAL-2026-029 | O | 9.2.1 | En SIM-PIMS-12 se observó que se establece el programa de auditorías internas anuales pero falta documentar algunos aspectos operativos específicos. El requisito 9.2.1 exige realizar auditorías internas a intervalos planificados. | "Frecuencia: una auditoría interna completa al año" [SIM-PIMS-12 §2] |
| HAL-2026-030 | O | 9.3.1 | En SIM-PIMS-13 se observó que se fija la revisión por la dirección pero requiere mayor detalle documental complementario. El requisito 9.3.1 exige que la alta dirección revise el PIMS a intervalos planificados. | "Es la primera revisión por la dirección de 2026; la anterior se realizó el 2025-12-15 y la siguiente se realizará en diciembre de 2026" [SIM-PIMS-13 §2] |
| HAL-2026-031 | O | 9.3.3 | En SIM-PIMS-13 se observó que se documentan las decisiones de mejora pero requiere mayor formalización en su seguimiento. El requisito 9.3.3 exige que los resultados incluyan decisiones de mejora y cambios, documentados. | "AC-01 Asignar S/ 15 000 adicionales para acelerar el plan de capacitación (OBJ-2)" [SIM-PIMS-13 §4] |
| HAL-2026-032 | O | A.1.2.9 | En RG-04 se observó que el registro de actividades de tratamiento omite activos vigentes del inventario como ACT-SRV-002 y ACT-SRV-003. El requisito A.1.2.9 E1 exige determinar y mantener de forma segura los registros necesarios. | "El registro se conserva en la Sistema PIMS-UNSA con acceso restringido a la OPDP." [SIM-PIMS-09 §1] |
| HAL-2026-033 | O | A.1.3.2 | En SIM-PIMS-33 se observó que se documentan las obligaciones y medios pero requiere mayor detalle operativo complementario. El requisito A.1.3.2 exige determinar y documentar las obligaciones legales y ofrecer los medios para cumplirlas. | "RAT (SIM-PIMS-09), avisos (SIM-PIMS-24), consentimientos (SIM-PIMS-21), ARCO-P (SIM-PIMS-10 y 25)" [SIM-PIMS-33 §2] |
| HAL-2026-034 | O | A.1.3.5 E2 | En SIM-PIMS-10 se observó que no se documenta un mecanismo específico para que los titulares modifiquen su consentimiento. El requisito A.1.3.5 E2 exige ofrecer un mecanismo para modificar o retirar el consentimiento. | "Retiro solicitado por el titular desde el portal" [RG-02] |
| HAL-2026-035 | O | A.1.3.6 | En SIM-PIMS-10 se observó que se declara el derecho de oposición pero requiere mayor desarrollo documental complementario. El requisito A.1.3.6 exige ofrecer un mecanismo para oponerse al tratamiento. | "Derechos de acceso, rectificación, cancelación, oposición y portabilidad (ARCO-P)" [SIM-PIMS-10 §1] |
| HAL-2026-036 | O | A.1.4.4 E2 | En SIM-PIMS-09 se observó que falta documentar el aseguramiento de la exactitud y actualización durante todo el ciclo de vida de los datos. El requisito A.1.4.4 E2 exige asegurar y documentar que los datos sean exactos y actualizados. | "Calidad: los datos se mantienen exactos y actualizados." [SIM-PIMS-02 §3] |
| HAL-2026-037 | O | A.1.4.6 E2 | En SIM-PIMS-26 se observó que falta un procedimiento documentado que detalle el proceso de eliminación más allá de la tabla de plazos. El requisito A.1.4.6 E2 exige eliminar o transformar los datos tan pronto dejen de ser necesarios. | "ACT-INF-007 / RAT-08 / Registro de proyectos y participantes de investigación / 10 años después del cierre del proyecto / Anonimización y borrado de identificadores" [SIM-PIMS-26 §2] |
| HAL-2026-038 | O | A.1.4.9 E2 | En SIM-PIMS-26 se observó que se detallan métodos en la tabla pero falta una política o procedimiento documentado formal de eliminación. El requisito A.1.4.9 E2 exige tener políticas, procedimientos o mecanismos documentados para la eliminación. | "Borrado seguro de la base y destrucción certificada de expedientes" [SIM-PIMS-26 §2] |
| HAL-2026-039 | O | A.2.4.2 E1 | En SIM-PIMS-26 §4 se observó que se define el plazo de 30 días pero no existe un procedimiento documentado específico para archivos temporales. El requisito A.2.4.2 E1 exige eliminar archivos temporales según procedimientos documentados y en un plazo definido. | "Las exportaciones y copias de trabajo con datos personales se borran al terminar la tarea y, como máximo, a los 30 días; la OTI purga las carpetas temporales de los servidores cada mes." [SIM-PIMS-26 §4] |
| HAL-2026-040 | O | A.2.4.3 E2 | En SIM-PIMS-23 §4 se observó que se prevé el borrado y devolución, pero no se evidencia que la política correspondiente esté a disposición del cliente. El requisito A.2.4.3 E2 exige poder devolver, transferir o eliminar datos de forma segura, y poner esa política a disposición del cliente. | "Devolver resultados y borrar en 30 días" [SIM-PIMS-23 §4] |
| HAL-2026-041 | O | A.3.4 | En SIM-PIMS-03 se observó que se definen los roles y responsabilidades pero requiere mayor detalle documental complementario. El requisito A.3.4 exige definir y asignar roles y responsabilidades de seguridad sobre el tratamiento de datos. | "Asignar las responsabilidades y autoridades de los roles relevantes del PIMS, según la cláusula 5.3 de ISO/IEC 27701:2025." [SIM-PIMS-03 §1] |
| HAL-2026-042 | O | A.3.5 E1 | En SIM-PIMS-05 se observó que el requisito de clasificar la información no cuenta con el esquema de clasificación documentado en los archivos evaluados. El requisito A.3.5 E1 exige clasificar la información según necesidades de seguridad, considerando datos personales. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha de la plataforma PIMS (atiende HAL-2025-E01)." [SIM-PIMS-05 §5] |
| HAL-2026-043 | O | A.3.7 E1, E2 | En SIM-PIMS-01 se observó que no se encuentran documentadas formalmente las reglas y procedimientos para la totalidad de transferencias internas y externas. El requisito A.3.7 E1, E2 exige tener reglas, procedimientos o acuerdos para todo tipo de transferencia de información. | "SIM-PIMS-01 §4 / Rol de la Universidad en el tratamiento de datos personales" [SIM-PIMS-01 §4] |
| HAL-2026-044 | O | A.3.11 | En SIM-PIMS-11 se observó que se establece formalmente el proceso de gestión de incidentes pero requiere mayor detalle documental complementario. El requisito A.3.11 exige planificar la gestión de incidentes definiendo y comunicando procesos y roles. | "Establecer cómo se reportan, evalúan y atienden los incidentes que afectan la seguridad de la información o los datos personales (controles A.3.11 y A.3.12 de ISO/IEC 27701:2025)." [SIM-PIMS-11 §1] |
| HAL-2026-045 | O | A.3.12 | En SIM-PIMS-11 se observó que se detalla el procedimiento de respuesta pero requiere mayor evidencia documental complementaria. El requisito A.3.12 exige responder a los incidentes según los procedimientos documentados. | "En 2026 se registraron 7 incidentes (simulados): 4 de severidad baja, 2 media y 1 alta" [SIM-PIMS-11 §6] |
| HAL-2026-046 | O | A.3.17 | En SIM-PIMS-07 se observó que se detallan acciones de concienciación y formación pero requiere mayor evidencia documental complementaria. El requisito A.3.17 exige dar al personal concienciación, formación y actualizaciones de seguridad según su función. | "Asegurar que el personal que trata datos personales tenga la competencia necesaria y conozca sus obligaciones..." [SIM-PIMS-07 §1] |
| HAL-2026-047 | O | A.3.18 E1, E2, E3 | En SIM-PIMS-05 se observó que no se evidencia un registro formal o procedimiento detallado sobre la identificación y firma de acuerdos de confidencialidad. El requisito A.3.18 E1, E2, E3 exige identificar, documentar, revisar y firmar acuerdos de confidencialidad. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-048 | O | A.3.19 E1, E2 | En SIM-PIMS-05 se observó que falta la definición y evidencia de la aplicación de reglas de escritorio y pantalla limpios. El requisito A.3.19 E1, E2 exige definir y hacer cumplir reglas de escritorio y pantalla limpios. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-049 | O | A.3.20 E1, E2 | En SIM-PIMS-26 se observó que no se documenta completamente la gestión del ciclo de vida de los medios de almacenamiento vinculada al esquema de clasificación. El requisito A.3.20 E1, E2 exige gestionar medios de almacenamiento en todo su ciclo de vida. | "Fijar cuánto tiempo se conserva cada conjunto de datos personales y cómo se elimina..." [SIM-PIMS-26 §1] |
| HAL-2026-050 | O | A.3.21 E1 | En SIM-PIMS-26 se observó que no se detalla el proceso de verificación de borrado seguro en equipos antes de su baja o reutilización. El requisito A.3.21 E1 exige verificar que los equipos se borren de forma segura antes de eliminarlos o reutilizarlos. | "Borrado seguro de la base y destrucción certificada de expedientes" [SIM-PIMS-26 §2] |
| HAL-2026-051 | O | A.3.22 E1 | En SIM-PIMS-05 se observó que faltan medidas específicas documentadas para la protección de datos en dispositivos de usuarios. El requisito A.3.22 E1 exige proteger los datos almacenados o accesibles en dispositivos de usuarios. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-052 | O | A.3.25 E3 | En SIM-PIMS-11 se observó que el procedimiento no evidencia el análisis estructurado de los registros de excepciones y fallos. El requisito A.3.25 E3 exige generar, guardar, proteger y analizar registros de actividad, excepciones y fallos. | "Todos los registros y sus acciones se conservan en el módulo Incidentes de la plataforma PIMS." [SIM-PIMS-11 §6] |
| HAL-2026-053 | O | A.3.26 E2 | En SIM-PIMS-05 se observó que la documentación no detalla la gestión de claves criptográficas asociada al uso de criptografía. El requisito A.3.26 E2 exige definir e implementar reglas de uso de criptografía, incluida la gestión de claves. | "Publicar una regla de envío seguro y habilitar carpetas compartidas cifradas (riesgo R-05)" [SIM-PIMS-14 §2] |
| HAL-2026-054 | O | A.3.27 E1, E2 | En SIM-PIMS-05 se observó que el documento no detalla el establecimiento ni la aplicación de reglas formales de desarrollo seguro. El requisito A.3.27 E1, E2 exige establecer y aplicar reglas de desarrollo seguro de software y sistemas. | "La Universidad aplica el programa de seguridad de la información de la OTI («Plan de seguridad de TI 2026»)..." [SIM-PIMS-05 §4] |
| HAL-2026-055 | O | A.3.28 E1, E2 | En SIM-PIMS-05 se observó que la documentación no evidencia la identificación, especificación y aprobación de requisitos de seguridad en aplicaciones. El requisito A.3.28 E1, E2 exige identificar y aprobar requisitos de seguridad al desarrollar o adquirir aplicaciones. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-056 | O | A.3.29 E1, E2 | En SIM-PIMS-05 se observó que no se evidencia el establecimiento, documentación, mantenimiento ni aplicación de principios de ingeniería de sistemas seguros. El requisito A.3.29 E1, E2 exige establecer, documentar, mantener y aplicar principios de ingeniería de sistemas seguros. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-057 | O | A.3.30 E1 | En SIM-PIMS-05 se observó que el documento no contempla directrices para la dirección, supervisión y revisión del desarrollo tercerizado. El requisito A.3.30 E1 exige dirigir, supervisar y revisar el desarrollo tercerizado. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-058 | O | A.3.31 E1 | En SIM-PIMS-05 se observó que la documentación no especifica los criterios de selección, protección y gestión de la información de prueba. El requisito A.3.31 E1 exige seleccionar, proteger y gestionar adecuadamente la información de prueba. | "La declaración completa, con los 78 controles del Anexo A de ISO/IEC 27701:2025, se mantiene en la pestaña «Anexo A» de la Matriz de Brecha..." [SIM-PIMS-05 §5] |
| HAL-2026-059 | O | DS016-2024 (seguimiento de HAL-2025-002) (reabre HAL-2025-002) | En SIM-PIMS-11 se observó que el procedimiento fue actualizado con el reglamento vigente cumpliendo el seguimiento del hallazgo previo. El requisito DS016-2024 exige la inclusión de criterios y plazos de notificación vigentes. | "Actualización por el reglamento vigente (HAL-2025-002)." [SIM-PIMS-11 §1] |
| HAL-2026-060 | O | A.7.4.9 (seguimiento de HAL-2025-E02) (reabre HAL-2025-E02) | En el plan de acción de HAL-2025-E02 se observó que la acción se encuentra al 75% y vencida sin cerrar. El requisito A.7.4.9 exige asegurar el cifrado en la transmisión de datos personales. | "Acción al 75 %, vencida el 2026-10-31 sin cerrar (core_auditactionplan del HAL-2025-E02)." [SIM-PIMS-14 §3] |
| HAL-2026-061 | M | 5.1 E7 | En SIM-PIMS-02 se observó que la política omite el compromiso explícito de promover la mejora continua del PIMS. El requisito 5.1 E7 exige que la alta dirección demuestre liderazgo y compromiso con el PIMS. | "Fijar objetivos de privacidad anuales, coherentes con esta política..." [SIM-PIMS-02 §4] |

## 6. Planes de acción propuestos

| Hallazgo | Acción correctiva | Responsable | Fecha compromiso | Verificación de eficacia |
|---|---|---|---|---|
| HAL-2026-001 | Actualizar y documentar formalmente los elementos faltantes en el alcance del PIMS. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar que el documento de alcance incluya y detalle todos los elementos exigidos por la norma. |
| HAL-2026-002 | Modificar la política de privacidad SIM-PIMS-02 para incorporar el compromiso formal de mejora continua del PIMS. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar que la nueva versión de la política incluya el compromiso de mejora continua aprobado. |
| HAL-2026-003 | Convocar al CPSI para la aprobación formal del plan de tratamiento y la aceptación de los riesgos residuales. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar el acta de aprobación del plan de tratamiento de riesgos por el CPSI. |
| HAL-2026-004 | Documentar formalmente la asignación y provisión de recursos necesarios para la operación del PIMS. | Dirección General de Administración | 2027-01-19 | Comprobar el registro documental de la provisión de recursos aprobada. |
| HAL-2026-005 | Modificar el programa de capacitación para incluir evaluaciones de conocimientos y desempeño posterior. | Unidad de Recursos Humanos | 2027-01-19 | Revisar los registros de capacitación para comprobar la inclusión de evaluaciones de eficacia. |
| HAL-2026-006 | Completar la revisión y firma de aprobación del procedimiento SIM-PIMS-08. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar que el documento cuente con las firmas de revisión y aprobación en la lista maestra. |
| HAL-2026-007 | Aprobar formalmente el procedimiento SIM-PIMS-08 para asegurar validez a los controles descritos. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar la vigencia formal del procedimiento en el sistema de gestión documental. |
| HAL-2026-008 | Someter el plan de tratamiento y SoA a la sesión del CPSI para su aprobación definitiva. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Verificar la emisión del acta de aprobación del plan de tratamiento de riesgos. |
| HAL-2026-009 | Obtener la aprobación formal del CPSI sobre el plan de tratamiento de riesgos. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-01-19 | Comprobar el estado aprobado del plan de tratamiento en la plataforma PIMS. |
| HAL-2026-010 | Actualizar el programa de auditoría interna para detallar explícitamente los elementos de planificación requeridos. | Oficina de Gestión de la Calidad | 2027-01-19 | Verificar que el programa de auditoría contenga todos los requisitos mínimos documentados. |
| HAL-2026-011 | Incorporar el análisis de las necesidades y expectativas de las partes interesadas en la siguiente acta de revisión por la dirección. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar que el siguiente informe o acta de revisión por la dirección incluya este acápite. |
| HAL-2026-012 | Actualizar el registro SIM-PIMS-14 incorporando las evidencias y notas de verificación de eficacia para las no conformidades cerradas. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar que el registro de no conformidades contenga la columna de eficacia debidamente completada. |
| HAL-2026-013 | Regularizar el archivo documental de los consentimientos C-017, C-020, C-022 y C-024 incorporando el respaldo firmado. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Verificar mediante nueva consulta al registro que no existan consentimientos sin respaldo documental. |
| HAL-2026-014 | Elaborar y someter a aprobación la Evaluación de Impacto en la Privacidad para el activo ACT-SRV-003. | Jefa de la Unidad de Salud y Psicopedagogía | 2027-01-19 | Comprobar el registro de la EIPD aprobada para el activo de telepsicología en la plataforma PIMS. |
| HAL-2026-015 | Gestionar la suscripción final del contrato de encargo con el proveedor ENC-02 antes del plazo establecido. | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la existencia del contrato de encargo firmado y registrado en SIM-PIMS-23. |
| HAL-2026-016 | Actualizar la matriz de avisos de privacidad para asegurar que todos los elementos normativos queden explícitamente verificados. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar la conformidad de los avisos de privacidad frente al requisito normativo. |
| HAL-2026-017 | Revisar los canales de difusión de los avisos de privacidad para garantizar su accesibilidad para los titulares. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Comprobar la disponibilidad pública y claridad de los avisos en el portal de transparencia. |
| HAL-2026-018 | Modificar el protocolo de atención de solicitudes de acceso (SIM-PIMS-10) para garantizar la entrega efectiva de copias de datos cuando se solicite. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar en los registros de respuestas ARCO-P que se adjunte la copia de los datos solicitados. |
| HAL-2026-019 | Actualizar el procedimiento SIM-PIMS-10 para incorporar los elementos faltantes de documentación. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar la completitud del procedimiento de atención de solicitudes ARCO-P. |
| HAL-2026-020 | Actualizar el documento SIM-PIMS-26 incorporando el plazo de conservación y método de eliminación para el activo ACT-INF-005. | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2027-01-19 | Comprobar que la tabla de conservación contenga el plazo definido para la bolsa de trabajo. |
| HAL-2026-021 | Completar la suscripción del contrato con el proveedor de aulas virtuales para respaldar jurídicamente la transferencia transfronteriza. | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar en el registro RG-06 que la base de transferencia figure documentada y no pendiente. |
| HAL-2026-022 | Ejecutar la firma de adendas y contratos de seguridad pendientes con los proveedores de servicios en la nube. | Oficina de Asesoría Jurídica | 2027-01-19 | Comprobar el estado vigente de los contratos y acuerdos de seguridad en el registro de proveedores. |
| HAL-2026-023 | Actualizar el documento SIM-PIMS-33 para profundizar en el enfoque de cumplimiento de cada norma de seguridad. | Oficina de Asesoría Jurídica | 2027-01-19 | Verificar la actualización del registro de requisitos legales y regulatorios. |
| HAL-2026-024 | Establecer y documentar un programa de pruebas periódicas de restauración de respaldos en la OTI. | Jefe de la OTI | 2027-01-19 | Comprobar la existencia de actas o registros de pruebas de restauración de copias de seguridad. |
| HAL-2026-025 | Ninguna acción correctiva adicional requerida; la SoA ha sido actualizada conforme al plan de transición. | Oficina de Protección de Datos Personales (OPDP) | 2027-01-19 | Verificar la existencia de la SoA actualizada con los 78 controles en la plataforma. |
| HAL-2026-026 | Actualizar la documentación de objetivos para incluir la totalidad de especificaciones normativas. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la conformidad documental de los objetivos de privacidad establecidos. |
| HAL-2026-027 | Asegurar la ejecución y documentación oportuna de las evaluaciones de riesgos programadas. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la realización de la evaluación de riesgos en el periodo planificado. |
| HAL-2026-028 | Consolidar los reportes periódicos de medición de indicadores en el sistema PIMS-UNSA. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar que el registro de medición de indicadores esté actualizado al periodo correspondiente. |
| HAL-2026-029 | Ejecutar las auditorías internas programadas cumpliendo con los plazos y alcances definidos. | Oficina de Gestión de la Calidad | 2027-02-18 | Verificar la emisión del informe de auditoría interna correspondiente al periodo. |
| HAL-2026-030 | Convocar y realizar las sesiones periódicas de revisión por la dirección de acuerdo con el cronograma. | Comité de Privacidad y Seguridad de la Información (CPSI) | 2027-02-18 | Verificar la existencia de actas de revisión por la dirección en los periodos planificados. |
| HAL-2026-031 | Actualizar el estado de ejecución de los acuerdos derivados de la revisión por la dirección. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar el cumplimiento de los acuerdos adoptados en la revisión por la dirección. |
| HAL-2026-032 | Modificar el documento SIM-PIMS-09 incorporando las actividades correspondientes a ACT-SRV-002 y ACT-SRV-003. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar mediante consulta al registro que la totalidad de activos inventariados figuren en el RAT. |
| HAL-2026-033 | Verificar la operatividad continua de los medios de atención al titular establecidos. | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2027-02-18 | Comprobar el funcionamiento correcto de los canales de atención a los titulares. |
| HAL-2026-034 | Actualizar el procedimiento SIM-PIMS-10 incorporando explícitamente el mecanismo para la modificación de consentimientos. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar que el procedimiento documente claramente la opción de modificar el consentimiento. |
| HAL-2026-035 | Revisar la operatividad del canal de recepción para solicitudes de oposición al tratamiento. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar el registro y atención correcta de solicitudes de oposición presentadas. |
| HAL-2026-036 | Incorporar en el registro de tratamientos o procedimientos específicos las pautas de validación y actualización de datos. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la existencia de pautas documentadas para la actualización de datos en los procesos. |
| HAL-2026-037 | Desarrollar y aprobar un procedimiento específico de eliminación y destrucción segura de datos personales. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la aprobación del procedimiento documentado de eliminación de datos. |
| HAL-2026-038 | Actualizar la normativa interna para contar con un procedimiento formal de eliminación de datos. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la existencia del procedimiento formal de eliminación aprobado. |
| HAL-2026-039 | Elaborar un protocolo documentado para la gestión y eliminación de archivos temporales en los servidores. | Jefe de la OTI | 2027-02-18 | Verificar la aprobación del protocolo técnico de eliminación de archivos temporales. |
| HAL-2026-040 | Asegurar que los convenios del Centro de Idiomas incluyan y pongan a disposición la política de tratamiento y borrado de datos. | Director del Centro de Idiomas | 2027-02-18 | Comprobar que los convenios reflejen la disposición de la política de borrado para los clientes. |
| HAL-2026-041 | Verificar la vigencia de las resoluciones de designación de roles en la estructura del PIMS. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar que los roles del PIMS estén debidamente asignados y comunicados. |
| HAL-2026-042 | Documentar el procedimiento y niveles de clasificación de la información institucional. | Jefe de la OTI | 2027-02-18 | Verificar la aprobación del documento de clasificación de información. |
| HAL-2026-043 | Documentar los flujos y reglas para la transferencia interna y externa de datos personales. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Comprobar la existencia del procedimiento documentado de transferencias de datos. |
| HAL-2026-044 | Verificar la difusión periódica de los canales de reporte de incidentes de seguridad. | Jefe de la OTI | 2027-02-18 | Comprobar la operatividad y registro correcto de los canales de comunicación de incidentes. |
| HAL-2026-045 | Asegurar el registro completo de las acciones de respuesta en el módulo de incidentes. | Jefe de la OTI | 2027-02-18 | Verificar que el registro de incidentes contenga el ciclo completo de atención. |
| HAL-2026-046 | Monitorear la participación del personal en las actividades de capacitación y concienciación. | Unidad de Recursos Humanos | 2027-02-18 | Comprobar el cumplimiento de las metas de capacitación establecidas en el plan. |
| HAL-2026-047 | Establecer un procedimiento y registro formal para la firma y custodia de acuerdos de confidencialidad. | Unidad de Recursos Humanos | 2027-02-18 | Verificar la existencia del registro centralizado de acuerdos de confidencialidad firmados. |
| HAL-2026-048 | Publicar y comunicar las reglas de escritorio y pantalla limpios para todas las oficinas. | Jefe de la OTI | 2027-02-18 | Comprobar mediante inspecciones la aplicación de las reglas de escritorio y pantalla limpios. |
| HAL-2026-049 | Documentar la gestión del ciclo de vida de los medios de almacenamiento con base en la clasificación. | Jefe de la OTI | 2027-02-18 | Verificar la existencia de directrices para la gestión y disposición de medios de almacenamiento. |
| HAL-2026-050 | Documentar el procedimiento de verificación de borrado seguro previo a la disposición de equipos. | Jefe de la OTI | 2027-02-18 | Comprobar la emisión de certificados de borrado seguro para equipos dados de baja. |
| HAL-2026-051 | Establecer lineamientos técnicos para la protección de datos en equipos y dispositivos de usuarios. | Jefe de la OTI | 2027-02-18 | Verificar la aplicación de medidas de protección en los dispositivos de los usuarios. |
| HAL-2026-052 | Actualizar el procedimiento de gestión de incidentes para incluir el análisis estructurado de logs y excepciones. | Jefe de la OTI | 2027-02-18 | Comprobar la existencia de reportes de análisis de registros de excepciones y fallos. |
| HAL-2026-053 | Documentar las reglas de uso de cifrado y el procedimiento de gestión de claves criptográficas. | Jefe de la OTI | 2027-02-18 | Verificar la aprobación del procedimiento de gestión de claves y cifrado. |
| HAL-2026-054 | Documentar las reglas y directrices para el desarrollo seguro de aplicaciones. | Jefe de la OTI | 2027-02-18 | Comprobar la existencia de directrices de desarrollo seguro en la OTI. |
| HAL-2026-055 | Establecer un protocolo para la revisión y aprobación de requisitos de seguridad en nuevas aplicaciones. | Jefe de la OTI | 2027-02-18 | Verificar la inclusión de requisitos de seguridad en los proyectos de software. |
| HAL-2026-056 | Documentar los principios de ingeniería de sistemas seguros aplicados en la infraestructura. | Jefe de la OTI | 2027-02-18 | Comprobar la adopción de principios de ingeniería segura en los diseños tecnológicos. |
| HAL-2026-057 | Incluir directrices de control y supervisión para contratos de desarrollo de software tercerizado. | Jefe de la OTI | 2027-02-18 | Verificar la aplicación de controles de supervisión en desarrollos tercerizados. |
| HAL-2026-058 | Documentar el procedimiento para el uso, protección y depuración de información en bases de prueba. | Jefe de la OTI | 2027-02-18 | Comprobar la existencia de directrices para el manejo seguro de datos de prueba. |
| HAL-2026-059 | Ninguna acción correctiva adicional requerida; el hallazgo anterior se encuentra cerrado y verificado. | Oficina de Protección de Datos Personales (OPDP) | 2027-02-18 | Verificar la operatividad del procedimiento de incidentes actualizado. |
| HAL-2026-060 | Completar el 25% restante de la acción correctiva del hallazgo HAL-2025-E02 para asegurar el cifrado de notas. | Jefe de la OTI | 2027-02-18 | Verificar la implementación completa y el cierre formal de la acción correctiva en el registro. |
| HAL-2026-061 | Modificar el documento SIM-PIMS-02 para incluir la declaración formal de liderazgo y mejora continua de la alta dirección. | Alta dirección | 2027-03-20 | Verificar la aprobación de la política actualizada con el compromiso de mejora continua. |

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

Durante la auditoría interna del PIMS 2026 de la Universidad Nacional de San Agustín de Arequipa (AUD-2026-001), se verificaron 108 requisitos frente a los criterios de las cláusulas 4 a 10 y los 78 controles del Anexo A de la norma ISO/IEC 27701:2025 y la política SIM-PIMS-02. Como resultado de la revisión documental, se identificaron 61 hallazgos clasificados en 24 No Conformidades (N), 33 Observaciones (O), 1 Mejora (M) y 15 requisitos sin evidencia, evidenciando debilidades críticas en la aprobación formal de planes de tratamiento de riesgos, el control de la información documentada, la gestión de proveedores y el cumplimiento de derechos de los titulares.

## Conclusions

- **Conformidad general y eficacia del PIMS (9.2.1):** Sobre la base de la evidencia revisada, el Sistema de Gestión de Información de Privacidad no cumple plenamente con todos los criterios de auditoría. Si bien existen elementos estructurales avanzados (con 33 requisitos conformes), la organización presenta deficiencias significativas en la implementación efectiva y formalización de sus procesos, tales como la falta de aprobación de los planes de tratamiento de riesgos (HAL-2026-003, HAL-2026-008, HAL-2026-009) y el control de documentos clave en estado de borrador (HAL-2026-006, HAL-2026-007).
- **Seguimiento de hallazgos anteriores (ISO 19011 6.7):** Se constató que los hallazgos previos HAL-2025-002, HAL-2025-003, HAL-2025-E01 y HAL-2025-E02 no han resultado eficaces y se han reabierto en el presente periodo (HAL-2026-010, HAL-2026-25, HAL-2026-059, HAL-2026-060), lo que denota debilidades en el cierre y verificación de la eficacia de las acciones correctivas (evidenciado también en HAL-2026-012).
- **Cumplimiento normativo y de controles de privacidad:** Se identificaron incumplimientos directos en la protección de datos personales y obligaciones con los titulares, destacando la omisión de Evaluaciones de Impacto en la Privacidad (EIPD) en activos sensibles (HAL-2026-014), la operación de proveedores sin contratos de encargo firmados (HAL-2026-015, HAL-2026-022) y deficiencias en la atención de solicitudes de acceso (HAL-2026-018), así como 15 requisitos que carecen de toda evidencia documental.

## Limitaciones

- Se identificaron 15 requisitos «Sin evidencia» (A.1.4.5, A.2.2.4, A.2.2.5, A.2.2.6, A.2.3.2, A.2.5.2, A.2.5.3, A.2.5.4, A.2.5.5, A.2.5.6, A.2.5.7, A.2.5.8, A.2.5.9, A.3.6, A.3.9), los cuales no pudieron ser evaluados.
- La presente auditoría se basó exclusivamente en revisión documental y pruebas sobre los registros de la base de datos (corte 2026-10-15); **no se realizaron entrevistas al personal ni muestreo o verificación en campo**.
- Los resultados, hallazgos y conclusiones presentados en este informe son una **propuesta** generada por el Agente de Evidencias y Auditoría del PIMS (AEA-PIMS) basándose estrictamente en los datos de entrada proporcionados, por lo que deben ser revisados, validados y asumidos formalmente por el equipo auditor interno de la institución.

## 10. Uso de inteligencia artificial en esta auditoría (ISO/IEC 42001:2023)

| Control de ISO/IEC 42001 (Tabla A.1) | Cómo se cumple en esta ejecución |
|---|---|
| A.4.4 Recursos de herramientas | Modelo gemini-3.5-flash-lite; agente v0.7.1; skills SK-02 v0.5, SK-03 v0.2, SK-04 v0.1; temperatura SK-03: 0.2; SK-02 y SK-04: la del modelo |
| A.7.5 Procedencia de los datos | Evidencias: 28 documentos vigentes; registros de la BD-PIMS-UNSA (volcados SQL de `bd_pims_unsa/`), con 9 pruebas sobre registros preparadas sin IA. El agente no lee la clave de la simulación |
| A.6.2.4 Verificación y validación | Verificador automático de citas, coherencia y cobertura: 237 observaciones. La medición contra la clave se hace aparte (paso F) |
| A.6.2.8 Registro de eventos | 17 llamadas al modelo; lo enviado y cada respuesta quedan en `llamadas/` y `metadatos.json` |
| A.9.4 Uso previsto | El agente **propone**; el equipo auditor revisa y aprueba. No certifica ni reemplaza entrevistas ni pruebas en campo |
| A.8.2 Información para los usuarios | Este apartado y el aviso de borrador al inicio del informe |
| Datos personales (Ley N.° 29733; C8) | Solo documentos sintéticos; en la carga a la BD los nombres se cambian por cargos |

La evaluación de impacto del propio agente (ISO/IEC 42001 A.5) es un documento aparte.

## 11. Aprobación

| Rol | Nombre | Fecha |
|---|---|---|
| Auditor líder | | |
