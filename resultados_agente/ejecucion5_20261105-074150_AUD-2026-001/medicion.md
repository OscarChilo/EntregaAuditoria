# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion5_20261105-074150_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | O | sí | no | — | SIM-PIMS-01 §2 y §3 determinan las cuestiones externas e internas, y §4 detalla el rol de responsable y encargado y su separación, pero no incluye la determinac |
| S-02 | 5.2 | N | Conforme | no | no | — | SIM-PIMS-02 establece la política de privacidad de la Universidad con los compromisos requeridos, la información documentada identificada, y los mecanismos de c |
| S-03 | 5.3 | N (o O) | N | sí | sí | — | SIM-PIMS-03 §2 asigna la responsabilidad de asegurar que el PIMS cumple los requisitos a la OPDP y detalla las responsabilidades generales de los roles, pero om |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §1 indica que el plan de tratamiento está pendiente de aprobación por los dueños de riesgo y el CPSI (E7 Contradicho). |
| S-05 | 6.2 | O (o N) | Conforme | no | no | — | SIM-PIMS-06 establece los objetivos de privacidad con indicadores, recursos, responsables, plazos y mecanismos de seguimiento y comunicación. |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 define las competencias requeridas y los registros de asistencia en la plataforma PIMS; sin embargo, §3 contradice la evaluación de la eficacia de l |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 establece los controles de identificación mediante encabezados, formato en plantilla institucional y el proceso de revisión y aprobación en la pl |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E2) | SIM-PIMS-09 y SIM-PIMS-05 establecen plazos y criterios de conservación limitados a la finalidad para las actividades de tratamiento. |
| S-09 | A.1.3.9 | N (o O) | Sin evidencia | no | no | Revisar: resultado incoherente con sus elementos | Ningún documento detalla la entrega específica de una copia de los datos solicitados por el titular conforme a este control específico. |
| S-10 | A.3.11 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E2) | SIM-PIMS-11 §1 y §3 define y establece el proceso, roles y responsabilidades para la gestión de incidentes, y se encuentra aprobado por el CPSI. |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E4, E6) | SIM-PIMS-12 documenta el programa de auditoría interna con frecuencia, métodos, responsabilidades, criterios, objetivos, alcance, independencia de auditores e i |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 §3 omite la información sobre cambios en las necesidades de las partes interesadas (9.3.2 e). |
| S-13 | 10.2 | N | O | no | no | — | SIM-PIMS-14 §2 registra la reacción, revisión, análisis de causas, búsqueda de no conformidades similares, acciones correctivas, cambios al PIMS y su naturaleza |

**Solo con la primera pasada del modelo:** 5 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | O | 1.ª pasada |
| S-02 | 5.2 | Conforme | Conforme | 2.ª pasada |
| S-03 | 5.3 | N | N | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | Conforme | 1.ª pasada |
| S-06 | 7.2 | N | N | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E2 sin cita verificable en el documento → se tratan como «Falta» |
| S-09 | A.1.3.9 | Sin evidencia | Sin evidencia | 2.ª pasada |
| S-10 | A.3.11 | Conforme | N | 2.ª pasada + ajuste del verificador: E2 sin cita verificable en el documento → se tratan como «Falta» |
| S-11 | 9.2.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E4, E6 sin cita verificable en el documento → se tratan como «Falta» |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | O | O | 1.ª pasada |

**Detectados:** 8 de 13 · **Clasificación exacta:** 7 de 13 · **No detectados pero con alerta para el revisor:** 1 de 5

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **5.1** (O): SIM-PIMS-02 §4 establece compromisos de la alta dirección como la política, los objetivos, recursos y requisitos, pero no aborda de forma explícita la comunicación de la importancia del PIMS, el logro
- **6.1.1** (N): SIM-PIMS-01 y SIM-PIMS-05 determinan los riesgos a partir del contexto y requisitos, planifican acciones de tratamiento integradas en los procesos y establecen el seguimiento de su eficacia.
- **6.1.2** (N): SIM-PIMS-04 define y aplica un proceso completo de evaluación de riesgos de privacidad, incluyendo criterios, dueños, análisis para titulares y organización, y conservación de registros.
- **8.3** (O): SIM-PIMS-05 detalla el plan de tratamiento y su avance parcial, pero el documento se encuentra en estado «pendiente de aprobación» por parte del CPSI (SIM-PIMS-05).
- **9.1** (N): SIM-PIMS-06 establece qué se mide, los métodos e indicadores, la frecuencia de medición y análisis, y los registros de desempeño y eficacia presentados a la dirección.
- **A.1.2.7** (N): SIM-PIMS-05 §3 identifica la falta de contrato de encargo con el proveedor de la plataforma de aulas virtuales (riesgo R-03) (A.1.2.7 E2).
- **A.1.3.4** (O): SIM-PIMS-02 §1 identifica al responsable y §7 describe la accesibilidad, pero no detalla la descripción completa del tratamiento (A.1.3.4 E2).
- **A.1.4.4** (O): SIM-PIMS-02 §3 menciona el principio de calidad de los datos, pero no documenta el aseguramiento durante su ciclo de vida.
- **A.1.4.6** (O): SIM-PIMS-05 §3 menciona la eliminación al final del tratamiento como control seleccionado, pero no detalla un procedimiento documentado.
- **A.3.8** (O): SIM-PIMS-05 §3 menciona la gestión de identidades como control seleccionado para el riesgo R-01, pero ningún documento describe el procedimiento detallado del ciclo completo (alta, cambios y baja).
- **A.3.14** (O): SIM-PIMS-05 §3 menciona el control A.3.14 para el riesgo R-02, pero el texto describe una deficiencia (fichas socioeconómicas en papel en un armario sin llave), evidenciando protección incompleta.
- **A.3.17** (N): SIM-PIMS-07 §1, §2 y §4 detalla el programa de capacitación, las competencias según los perfiles de funciones y las campañas de concienciación periódicas.
- **A.3.24** (O): SIM-PIMS-08 §4 contempla el mantenimiento de copias de seguridad diarias, pero no aporta evidencia sobre su prueba regular.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 documentan la generación y protección de registros de actividad en la plataforma PIMS, pero SIM-PIMS-11 §4 no detalla un análisis periódico de excepciones y fallos.
- **A.3.26** (O): SIM-PIMS-05 §3 e SIM-PIMS-14 §4 mencionan la aplicación de criptografía para mitigar el riesgo R-05, sin detallar reglas formales ni la gestión de claves.

## 3. Distribución de resultados

O: 12, Conforme: 40, N: 12, Sin evidencia: 44
