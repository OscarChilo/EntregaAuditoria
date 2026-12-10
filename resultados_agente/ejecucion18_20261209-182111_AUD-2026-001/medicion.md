# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion18_20261209-182111_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | N | sí | sí | — | SIM-PIMS-01 §2 y §3 determinan las cuestiones externas e internas del PIMS; sin embargo, no incluyen la determinación de si el cambio climático es una cuestión  |
| S-02 | 5.2 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E5) | SIM-PIMS-02 establece la política de privacidad de la información, sus compromisos, su disponibilidad documentada y sus mecanismos de comunicación y difusión. |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2 y §3 asignan las responsabilidades y autoridades, incluyendo expresamente la función de asegurar el cumplimiento de la norma (E2) y de informar a |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §6 no cuenta con la aprobación del plan por los dueños del riesgo ni la aceptación de los riesgos residuales (E7 Contradicho ← "El plan se presentó  |
| S-05 | 6.2 | O (o N) | O | sí | sí | Revisar: Conforme apoyado en citas débiles (E1, E7) | SIM-PIMS-06 establece los objetivos de privacidad medibles, coherentes con la política, con sus planes de acción y conservación documentada. |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 §3 indica que no se evalúa la eficacia de la capacitación en 2026, limitándose a considerar suficiente la asistencia completa (7.2 E4). |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 establece las reglas de identificación, formato y aprobación, pero RG-09 y SIM-PIMS-05 muestran evidencia contraria al mantenerse un documento de |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | Revisar: O apoyado en citas débiles (E1) | SIM-PIMS-26 §2 establece la tabla de plazos de conservación, si bien presenta campos pendientes en la base de egresados y bolsa de trabajo. |
| S-09 | A.1.3.9 | N (o O) | O | sí | no | — | SIM-PIMS-10 §2 ofrece canales para solicitarla, pero RG-08 (ARCO-2026-0003) muestra que ante una solicitud de copia de datos solo se informó qué datos se tratan |
| S-10 | A.3.11 | N | Conforme | no | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-11 §1 y §3 y SIM-PIMS-03 §2 definen, establecen y comunican el proceso, roles y responsabilidades para la gestión de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | — | SIM-PIMS-12 §3 designa como auditor líder a la Jefa de la OPDP y a personal de la OPDP y OTI en el equipo, lo cual contradice la propia regla de independencia d |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 omite la entrada sobre los cambios en las necesidades y expectativas de las partes interesadas (E3). |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 §2 muestra que en el registro de no conformidades no se documenta la verificación de eficacia de las acciones correctivas (10.2 E6). |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 detalla las comunicaciones internas y externas especificando qué, cuándo, a quién y cómo se comunica. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | RG-01 muestra 4 excepciones de consentimientos vigentes de salud y socioeconómicos registrados sin el formulario firmado adjunto (A.1.2.5 E2). |
| S-16 | A.1.2.6 | N | N | sí | sí | — | RG-03 muestra que el activo ACT-SRV-003 (Telepsicología) no cuenta con evaluación de impacto en la privacidad a pesar de tratar datos sensibles (A.1.2.6 E1). |
| S-17 | 9.1 | N (o O) | O | sí | no | Revisar: Conforme apoyado en citas débiles (E2) | SIM-PIMS-06 y SIM-PIMS-32 determinan qué se mide, métodos, frecuencias, análisis y conservación documentada de los resultados del desempeño. |

**Solo con la primera pasada del modelo:** 9 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | N | 1.ª pasada + ajuste del verificador: E2 sin cita verificable → «Falta» |
| S-02 | 5.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E5 con cita débil → como máximo O |
| S-03 | 5.3 | Conforme | Conforme | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E7 con cita débil → como máximo O |
| S-06 | 7.2 | O | N | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | O | N | 2.ª pasada + ajuste del verificador: E1 con cita débil → como máximo O |
| S-09 | A.1.3.9 | O | O | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 2.ª pasada |
| S-11 | 9.2.2 | N | N | 2.ª pasada |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | O | N | 2.ª pasada |
| S-14 | 7.4 | Conforme | Conforme | 2.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | N | N | 1.ª pasada |
| S-17 | 9.1 | Conforme | O | 2.ª pasada + ajuste del verificador: E2 con cita débil → como máximo O |

**Detectados:** 13 de 17 · **Clasificación exacta:** 11 de 17 · **No detectados pero con alerta para el revisor:** 2 de 4

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (O): SIM-PIMS-01 §6 define los procesos incluidos y las consideraciones para determinar el alcance del PIMS como información documentada.
- **5.1** (N): SIM-PIMS-02 §4 y SIM-PIMS-13 §5 muestran el liderazgo de la alta dirección, aunque la revisión por la dirección concluye que la eficacia es parcial por el incumplimiento de objetivos.
- **7.5.3** (N): SIM-PIMS-08 se encuentra en estado de borrador y pendiente de firma, y RG-09 confirma que SIM-PIMS-05 y SIM-PIMS-08 no están aprobados en la lista maestra (7.5.3).
- **8.1** (N): SIM-PIMS-05 y SIM-PIMS-23 muestran que el proveedor de aulas virtuales opera sin contrato de encargo firmado (8.1 E5 incompleto/riesgo).
- **8.3** (N): SIM-PIMS-04 §7 y SIM-PIMS-29 conservan los resultados de la implementación; sin embargo, SIM-PIMS-05 § Encabezado y §3 indican que el plan de tratamiento se encuentra presentado al CPSI pero pendiente
- **9.2.1** (N): SIM-PIMS-12 establece la realización de auditorías internas a intervalos planificados para verificar la conformidad y eficacia del PIMS.
- **A.1.2.3** (O): SIM-PIMS-09 §2 define la base legal de cada actividad de tratamiento y el mismo documento §1 establece el mecanismo para demostrar su cumplimiento.
- **A.1.3.2** (O): SIM-PIMS-24 §2 y SIM-PIMS-10 §1 documentan las obligaciones y derechos de los titulares, y SIM-PIMS-10 §2 detalla los medios de contacto.
- **A.1.3.3** (O): SIM-PIMS-24 §2 detalla el contenido de la información a entregar y §1 especifica que se muestra en el momento de la recogida.
- **A.1.3.4** (O): SIM-PIMS-24 §2 e §1 definen la identificación del responsable, la descripción del tratamiento y los canales accesibles de publicación.
- **A.1.3.5** (O): SIM-PIMS-10 y RG-02 evidencian el mecanismo de retiro de consentimiento, pero falta documentar el mecanismo específico para su modificación (A.1.3.5 E2).
- **A.1.3.6** (O): SIM-PIMS-10 §5 declara la posibilidad de ejercer la oposición y describe el mecanismo de atención.
- **A.1.3.7** (O): SIM-PIMS-10 §2 e §5 establecen los procedimientos y medios para el acceso, rectificación y supresión de datos.
- **A.1.3.8** (O): SIM-PIMS-10 §6 indica que se informa por escrito a los terceros, pero el documento carece de un procedimiento o mecanismo formal específico para dicha comunicación.
- **A.1.4.2** (O): SIM-PIMS-02 §3 define el principio de proporcionalidad para la recolección de datos; no se documentan objetivos o mecanismos específicos de limitación en la norma del proceso.
- **A.1.4.3** (O): SIM-PIMS-02 §3 establece los principios de legalidad, finalidad y proporcionalidad; faltan los mecanismos documentados específicos de limitación del tratamiento.
- **A.1.4.4** (O): SIM-PIMS-02 §3 menciona el principio de calidad de los datos; sin embargo, no se documenta un aseguramiento formal durante todo su ciclo de vida.
- **A.1.4.6** (O): SIM-PIMS-26 §2 detalla los métodos de eliminación, pero el documento no describe un procedimiento documentado completo para identificar el momento en que los datos dejan de ser necesarios.
- **A.1.4.9** (O): SIM-PIMS-26 §2 y §3 describen mecanismos de borrado y destrucción, aunque el documento carece de una política o procedimiento formal documentado de eliminación.
- **A.2.2.2** (O): SIM-PIMS-23 §4 identifica los convenios donde la UNSA actúa como encargada y detalla las instrucciones asociadas.
- **A.2.4.3** (O): SIM-PIMS-23 §4 contempla la devolución y borrado de los datos en los convenios, pero no evidencia que dicha política se ponga a disposición del cliente.
- **A.2.5.7** (O): SIM-PIMS-23 §4 registra la inexistencia de subcontratistas en los convenios analizados del Centro de Idiomas.
- **A.2.5.8** (O): SIM-PIMS-23 §4 establece el control sobre subcontratistas conforme a las condiciones de los convenios vigentes.
- **A.2.5.9** (O): SIM-PIMS-23 §4 registra los parámetros de subcontratación y la gestión de avisos aplicables.
- **A.3.5** (O): SIM-PIMS-01 y otros documentos establecen niveles de clasificación como uso interno o pública, pero no definen un esquema que considere de manera integral los datos personales y sus dimensiones de con
- **A.3.7** (N): SIM-PIMS-17 contempla canales y reglas de comunicación, pero no asegura de forma completa que cubran todos los medios dentro y fuera de la organización (A.3.7 E2).
- **A.3.8** (N): SIM-PIMS-05 §3 contempla la gestión de identidades (A.3.8) dentro del plan de tratamiento para mitigar el riesgo de acceso no autorizado.
- **A.3.9** (O): SIM-PIMS-03 §2 establece las atribuciones del Jefe de la OTI para bloquear accesos, pero falta desarrollar formalmente la política o reglas de control de acceso requeridas.
- **A.3.10** (O): SIM-PIMS-23 establece contratos de encargo con proveedores, pero existen casos pendientes como el proveedor de aulas virtuales sin contrato firmado (HAL-2025-001) (A.3.10 E2).
- **A.3.13** (O): SIM-PIMS-33 §1, §3 y su historial documentan y mantienen actualizados los requisitos legales y el enfoque para su cumplimiento.
- **A.3.17** (N): SIM-PIMS-07 §1, §2 y §4 detallan la formación, concienciación y actualizaciones periódicas según la función de cada persona.
- **A.3.23** (O): SIM-PIMS-05 §5 indica que el control A.3.23 de autenticación segura aplica e implementa por el riesgo R-01, pero no especifica los procedimientos según las restricciones de acceso.
- **A.3.26** (O): SIM-PIMS-05 §3 e SIM-PIMS-29 §4 seleccionan e implementan criptografía para el riesgo R-05, pero no detallan las reglas específicas de gestión de claves.

## 3. Distribución de resultados

N: 20, Conforme: 32, O: 30, SIM-PIMS-30 §1 y §6 detallan la planificación y control de los cambios al PIMS considerando propósito, consecuencias, recursos y responsabilidades.: 1, Sin evidencia: 25
