# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion19_20261209-182804_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-01 §2 y §3 detallan las cuestiones externas e internas; §4 define el rol de responsable y encargado, así como su gestión separada. |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 establece la política de privacidad y su difusión, pero el compromiso de mejora continua del PIMS (E4) falta en el texto vigente de la política (reg |
| S-03 | 5.3 | N (o O) | N | sí | sí | — | SIM-PIMS-03 §2 asigna la responsabilidad de asegurar que el PIMS cumple los requisitos de la norma (E2), pero omite expresamente la segunda responsabilidad espe |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 y SIM-PIMS-29 detallan opciones, controles, SoA y el programa de seguridad de TI, pero el plan de tratamiento se encuentra pendiente de aprobación y |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E4) / Revisar: Conforme apoyado en citas débiles (E1, E7) | SIM-PIMS-06 define objetivos coherentes, medibles, con requisitos aplicables, plan de acción, recursos, responsable, plazo, seguimiento, comunicación y disponib |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 §3 indica que en 2026 no se evalúa la eficacia de la capacitación posterior (7.2 E4). |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 y SIM-PIMS-08 §1 exigen revisión y aprobación, pero RG-09 y el estado de SIM-PIMS-05 y SIM-PIMS-08 muestran documentos en uso sin aprobación form |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | Revisar: O apoyado en citas débiles (E1) | SIM-PIMS-26 §1 y §2 definen plazos de conservación para la mayoría de activos, pero la bolsa de trabajo carece de plazo definido («—» en SIM-PIMS-26 §2 y riesgo |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 §2 define los canales para presentar solicitudes; sin embargo, la prueba sobre registros RG-08 evidencia en el caso ARCO-2026-0003 que ante una soli |
| S-10 | A.3.11 | N | Conforme | no | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-11 define formalmente el procedimiento, los canales de reporte y los roles para la gestión de incidentes de seguridad y privacidad. |
| S-11 | 9.2.2 | N | N | sí | sí | — | SIM-PIMS-12 y SIM-PIMS-18 establecen el programa, métodos, criterios y requisitos de los auditores; sin embargo, SIM-PIMS-20 §2 evalúa el programa anterior pero |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 §3 incluye la mayoría de entradas requeridas; sin embargo, omite revisar los cambios en las necesidades y expectativas de las partes interesadas (E3 |
| S-13 | 10.2 | N | N | sí | sí | Revisar: O apoyado en citas débiles (E6, E9) | SIM-PIMS-14 documenta la reacción, causa, acciones y cambios al PIMS, pero las verificaciones de eficacia de hallazgos anteriores se encuentran pendientes para  |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2, §3 y §4 establecen los contenidos, momentos, destinatarios y medios de las comunicaciones internas, de auditoría y externas. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-09 §2 define la base legal de consentimiento para Bienestar; sin embargo, RG-01 registra 4 excepciones con consentimientos vigentes sin evidencia del o |
| S-16 | A.1.2.6 | N | N | sí | sí | Revisar: resultado incoherente con sus elementos | RG-03 muestra que el activo ACT-SRV-001 presenta riesgo residual no aceptable por falta de contrato y ACT-SRV-003 carece de evaluación de impacto (A.1.2.6). |
| S-17 | 9.1 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3) / Revisar: Conforme apoyado en citas débiles (E2) | SIM-PIMS-06, SIM-PIMS-32 y SIM-PIMS-13 determinan qué se mide, métodos, periodicidad, análisis e información documentada de la evaluación del desempeño. |

**Solo con la primera pasada del modelo:** 8 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | Conforme | 2.ª pasada |
| S-02 | 5.2 | O | N | 1.ª pasada + ajuste del verificador: E5 sin cita verificable → «Falta» |
| S-03 | 5.3 | N | N | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E4 sin cita verificable → «Falta»; E7 con cita débil → como máximo O |
| S-06 | 7.2 | O | N | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | O | O | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 2.ª pasada |
| S-11 | 9.2.2 | N | N | 1.ª pasada |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | O | N | 2.ª pasada + ajuste del verificador: E2, E8 sin cita verificable → «Falta»; E6, E9 con cita débil → como máximo O |
| S-14 | 7.4 | Conforme | Conforme | 1.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | O | N | 2.ª pasada |
| S-17 | 9.1 | Conforme | N | 2.ª pasada + ajuste del verificador: E3 sin cita verificable → «Falta»; E2 con cita débil → como máximo O |

**Detectados:** 14 de 17 · **Clasificación exacta:** 12 de 17 · **No detectados pero con alerta para el revisor:** 1 de 3

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (N): SIM-PIMS-01 §6 define el alcance considerando cuestiones y partes interesadas, abarca el tratamiento de datos personales y está documentado en el archivo SIM-PIMS-01.
- **7.5.3** (O): SIM-PIMS-08 §4 describe los controles de disponibilidad, protección, almacenamiento, control de cambios, conservación y documentos externos; sin embargo, RG-09 revela que documentos clave del PIMS ope
- **8.1** (O): SIM-PIMS-01 §7, SIM-PIMS-03 §2, SIM-PIMS-05 §2, SIM-PIMS-30 §6 y SIM-PIMS-23 §2 planifican e implementan procesos y controles; no obstante, el plan de tratamiento SIM-PIMS-05 se encuentra pendiente de
- **8.3** (N): SIM-PIMS-05 §7 conserva registros de avance, pero SIM-PIMS-05 §1 evidencia que el plan de tratamiento de riesgos de privacidad se encuentra pendiente de aprobación formal.
- **A.1.2.4** (N): SIM-PIMS-09 §2 e SIM-PIMS-24 §3 describen el tratamiento con consentimiento y los avisos, pero la prueba sobre registros RG-01 muestra 4 excepciones en la categoría de salud y socioeconómicos sin evid
- **A.1.3.2** (N): SIM-PIMS-01 §2 documenta las obligaciones legales y regulatorias externas; SIM-PIMS-10 §2 establece el formulario ARCO-P como medio para ejercerlas; SIM-PIMS-02 §8 fija el punto de contacto actualizad
- **A.1.3.4** (O): SIM-PIMS-24 §2 y §1 documentan la identificación del responsable, la descripción del tratamiento y su accesibilidad mediante avisos y publicación en transparencia.
- **A.1.3.5** (O): SIM-PIMS-10 §5 y RG-02 demuestran el mecanismo para retirar el consentimiento, pero no se detalla un mecanismo específico para modificarlo.
- **A.1.4.2** (O): SIM-PIMS-02 §3 define la proporcionalidad en la recolección; no se documentan los objetivos o mecanismos específicos de limitación de la recolección.
- **A.1.4.3** (O): SIM-PIMS-02 §3 establece la finalidad del tratamiento; no se documentan los mecanismos específicos de limitación del tratamiento.
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece el principio de calidad de los datos; falta el aseguramiento documentado durante todo su ciclo de vida.
- **A.1.5.4** (N): RG-07 registra una operación de transferencia transfronteriza sin documentar adecuadamente, evidenciando incumplimiento en el registro de transferencias (A.1.5.4 E1).
- **A.2.4.3** (O): SIM-PIMS-23 §4 y SIM-PIMS-26 §2 recogen la capacidad de devolución o eliminación, pero no evidencian que dicha política se ponga a disposición del cliente.
- **A.2.5.7** (O): SIM-PIMS-23 §4 registra que no se emplean subcontratistas en los convenios actuales del Centro de Idiomas.
- **A.2.5.8** (O): SIM-PIMS-23 §4 documenta la ausencia de subcontratistas bajo el rol de encargado, cumpliendo la restricción contractual.
- **A.2.5.9** (O): SIM-PIMS-23 §4 establece que no hay subcontratistas, pero no documenta el procedimiento ni la oportunidad para informar altas o reemplazos bajo autorización general (A.2.5.9 E1 y E2).
- **A.3.5** (N): SIM-PIMS-01 y SIM-PIMS-05 §5 documentan el esquema de clasificación de la información y la consideración específica de los datos personales.
- **A.3.7** (N): SIM-PIMS-17 define la matriz de comunicaciones internas, de auditoría y externas para el manejo de la información con datos personales.
- **A.3.9** (N): SIM-PIMS-03 y SIM-PIMS-05 establecen las funciones y los controles técnicos para el otorgamiento y la gestión de accesos por parte de la OTI.
- **A.3.10** (N): SIM-PIMS-23 exige contratos con controles del Anexo A, pero el proveedor de aulas virtuales opera sin contrato firmado, constituyendo la no conformidad HAL-2025-001.
- **A.3.13** (N): SIM-PIMS-33 identifica los requisitos legales, reglamentarios y contractuales vigentes y detalla su enfoque de cumplimiento y actualización mensual.
- **A.3.16** (N): SIM-PIMS-12 y SIM-PIMS-18 regulan la ejecución periódica de auditorías internas para verificar el cumplimiento del PIMS.
- **A.3.17** (N): SIM-PIMS-07 establece un programa estructurado de formación y capacitación diferenciado por perfiles de riesgo y campañas de concienciación.
- **A.3.18** (O): SIM-PIMS-02 regula las obligaciones de confidencialidad en políticas y contratos, pero falta un procedimiento específico independiente para la identificación y firma sistemática de acuerdos de confide
- **A.3.20** (N): SIM-PIMS-26 y SIM-PIMS-01 definen las pautas de conservación, transporte y eliminación de medios según la clasificación de la información.
- **A.3.23** (O): SIM-PIMS-05 §5 registra la implementación del control de autenticación segura para el riesgo R-01, aunque no detalla los procedimientos completos asociados a todas las restricciones de acceso.
- **A.3.24** (O): SIM-PIMS-29 y los planes de TI mencionan la existencia de respaldos diarios, pero no detallan evidencia documentada de pruebas periódicas de restauración de las copias de seguridad.
- **A.3.25** (O): SIM-PIMS-11 y SIM-PIMS-08 describen la generación y protección de registros de incidentes y del PIMS; no se evidencia el análisis sistemático de registros de actividad, excepciones y fallos.
- **A.3.26** (O): SIM-PIMS-05 y SIM-PIMS-14 identifican controles de criptografía y cifrado de transmisiones; falta documentar la gestión de claves criptográficas.
- **A.3.27** (O): SIM-PIMS-05 menciona el programa de seguridad de la OTI que incluye desarrollo seguro; falta evidencia de la aplicación sistemática de estas reglas en el software.

## 3. Distribución de resultados

Conforme: 46, N: 28, O: 19, Sin evidencia: 15
