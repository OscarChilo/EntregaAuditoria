# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion8_20261202-215757_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | O | sí | no | — | SIM-PIMS-01 §2 y §3 describen las cuestiones externas e internas, y §4 detalla los roles de responsable y encargado y su gestión por separado; no incluye la det |
| S-02 | 5.2 | N | O | no | no | — | SIM-PIMS-02 establece la política de privacidad, su adecuación, marco de objetivos, cumplimiento normativo, disponibilidad documental y difusión interna y exter |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2 y §3 asignan y comunican las responsabilidades y autoridades, incluyendo expresamente a la jefa de la OPDP para asegurar el cumplimiento de la no |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §3, §4, §5 y §6 documenta las opciones de tratamiento, los controles, el programa de seguridad y la conservación de la información, pero SIM-PIMS-05 |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E4) | SIM-PIMS-06 establece los objetivos de privacidad con metas, seguimiento, comunicación, actualización y un plan detallado. |
| S-06 | 7.2 | N | O | no | no | — | SIM-PIMS-07 determina las competencias, los perfiles, las acciones formativas y conserva registros, pero explícitamente no evalúa la eficacia de las acciones de |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 define las reglas de identificación, formato, revisión y aprobación de la información documentada. |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | — | SIM-PIMS-09 §2 define plazos de conservación para la mayoría de actividades, pero SIM-PIMS-05 §3 evidencia incumplimientos en la bolsa de trabajo (conservación  |
| S-09 | A.1.3.9 | N (o O) | Sin evidencia | no | no | — | SIM-PIMS-10 menciona los derechos ARCO-P generales, pero no establece ni regula la entrega específica de una copia de los datos al titular cuando la solicite (A |
| S-10 | A.3.11 | N | Conforme | no | no | — | SIM-PIMS-11 define, establece y comunica el proceso, roles y responsabilidades para la gestión de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1) | SIM-PIMS-12 establece el programa de auditoría con los contenidos exigidos, considerando resultados previos y manteniendo la información documentada. |
| S-12 | 9.3.2 | N (o O) | O | sí | no | — | SIM-PIMS-13 omite la revisión de cambios en las necesidades y expectativas de las partes interesadas (9.3.2 c) (SIM-PIMS-13 §3). |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 omite la verificación de la eficacia de las acciones correctivas implementadas para las no conformidades de 2026 (E6 Falta) (SIM-PIMS-14 §2). |

**Solo con la primera pasada del modelo:** 5 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | O | 1.ª pasada |
| S-02 | 5.2 | O | O | 1.ª pasada |
| S-03 | 5.3 | Conforme | Conforme | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E4 sin cita verificable en el documento → se tratan como «Falta» |
| S-06 | 7.2 | O | O | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | O | O | 1.ª pasada |
| S-09 | A.1.3.9 | Sin evidencia | Sin evidencia | 2.ª pasada + regla de ausencia total: ningún documento aporta evidencia y la norma no exige información documentada → «Sin evidencia» (se pide evidencia) |
| S-10 | A.3.11 | Conforme | Conforme | 1.ª pasada |
| S-11 | 9.2.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E1 sin cita verificable en el documento → se tratan como «Falta» |
| S-12 | 9.3.2 | O | O | 1.ª pasada |
| S-13 | 10.2 | N | N | 1.ª pasada |

**Detectados:** 7 de 13 · **Clasificación exacta:** 3 de 13 · **No detectados pero con alerta para el revisor:** 0 de 6

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **5.1** (O): SIM-PIMS-02 §4, SIM-PIMS-03 §2 y SIM-PIMS-13 §5 evidencian el liderazgo, los compromisos, los recursos, la comunicación y el apoyo de la alta dirección, aunque la política omitió explícitamente el com
- **6.1.1** (N): SIM-PIMS-01 y SIM-PIMS-05 determinan los riesgos considerando el contexto y planifican las acciones integradas y evaluadas en su eficacia.
- **8.1** (O): SIM-PIMS-01, SIM-PIMS-03, SIM-PIMS-05 y SIM-PIMS-09 planifican, implementan y controlan los procesos, pero SIM-PIMS-05 §5 muestra que los contratos con encargados externos relevantes (R-03) se encuent
- **8.3** (O): SIM-PIMS-05 §3 e §6 detalla los avances de mitigación de los riesgos, pero el plan de tratamiento global se encuentra presentado al CPSI y pendiente de aprobación formal.
- **A.1.2.3** (N): SIM-PIMS-09 documenta la base legal vinculada a cada finalidad y el registro necesario para demostrar su cumplimiento.
- **A.1.2.7** (N): SIM-PIMS-05 §3 indica que el proveedor de aulas virtuales opera con hallazgo en trámite de contrato y control pendiente (R-03).
- **A.1.3.8** (O): SIM-PIMS-10 §6 declara la obligación de informar a terceros por escrito pero omite desarrollar el procedimiento o mecanismo detallado para hacerlo.
- **A.1.4.2** (O): SIM-PIMS-05 §3 muestra que se identificó y mitigó un riesgo por recolección o tratamiento excesivo (publicación con DNI completo), pero no define un criterio general de minimización aplicable a todos 
- **A.1.4.3** (O): SIM-PIMS-05 §3 incluye acciones para limitar el tratamiento en Admisión, pero no detalla mecanismos generales documentados para limitar el tratamiento en el resto de los procesos del alcance.
- **A.1.4.4** (O): SIM-PIMS-02 declara el principio de calidad y exactitud, pero no documenta de forma completa el aseguramiento de los datos durante todo su ciclo de vida (A.1.4.4 E2).
- **A.1.4.6** (N): SIM-PIMS-05 §3 y SIM-PIMS-09 §2 indican los plazos de conservación, pero no se evidencia un procedimiento documentado específico para la eliminación o anonimización de los datos cuando dejan de ser ne
- **A.1.4.9** (N): SIM-PIMS-05 §3 e Identificadores en SIM-PIMS-08 mencionan registros de eliminación, pero SIM-PIMS-08 se encuentra en estado de borrador y pendiente de firma, careciendo de un procedimiento formal docu
- **A.1.4.10** (O): SIM-PIMS-05 §3 e Identifica el control criptográfico y de transmisión, pero evidencia deficiencias previas (envío sin cifrar) que requirieron acciones correctivas en curso.
- **A.1.5.3** (O): SIM-PIMS-09 §2 menciona de forma genérica que los servidores están en el extranjero, pero no especifica detalladamente los países u organismos internacionales de destino.
- **A.2.2.3** (O): SIM-PIMS-09 §2 indica la finalidad de calificar exámenes según instrucciones de la institución, pero carece de las instrucciones documentadas del cliente.
- **A.3.7** (O): SIM-PIMS-05 identifica riesgos en la transmisión de datos pero no detalla reglas o procedimientos integrales que cubran todas las transferencias internas y externas.
- **A.3.10** (N): SIM-PIMS-02 §7 y SIM-PIMS-05 §3 establecen la entrega de políticas y la selección de controles de seguridad en acuerdos con proveedores según el tipo de relación de encargo.
- **A.3.23** (O): SIM-PIMS-05 §3 y SIM-PIMS-14 §2 (NC-2026-01) identifican la implementación del doble factor como control, pero no se describe el procedimiento completo vinculado a las restricciones de acceso.
- **A.3.24** (O): SIM-PIMS-08 §4 menciona la existencia de copias de seguridad diarias en el servidor de la OTI, pero no detalla actividades de prueba regular de las mismas.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 indican que se generan y protegen registros en la bitácora de seguridad, sin embargo no se evidencia el análisis de los registros de actividad, excepciones y fallos.
- **A.3.26** (O): SIM-PIMS-05 §3 menciona el control A.3.26 Criptografía asociado al riesgo R-05, pero no detalla las reglas definidas de uso de criptografía ni la gestión de claves.

## 3. Distribución de resultados

O: 20, Conforme: 36, N: 10, Sin evidencia: 40, M: 2
