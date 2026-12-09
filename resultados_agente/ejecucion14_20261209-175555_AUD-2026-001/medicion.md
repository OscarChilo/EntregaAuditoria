# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion14_20261209-175555_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | N | sí | sí | — | SIM-PIMS-01 §2 y §3 determinan las cuestiones externas e internas; §4 define los roles de responsable y encargado, así como su gestión por separado. El elemento |
| S-02 | 5.2 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E4, E5) | SIM-PIMS-02 establece la política de privacidad con sus contenidos mínimos, se encuentra documentada como información controlada y se difunde internamente y a l |
| S-03 | 5.3 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3) | SIM-PIMS-03 asigna y comunica formalmente las responsabilidades y autoridades, incluyendo las dos específicas exigidas a la Jefa de la OPDP. |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §6 indica que la aprobación del plan por los dueños de riesgo y la aceptación de los riesgos residuales se encuentran pendientes. |
| S-05 | 6.2 | O (o N) | O | sí | sí | Revisar: Conforme apoyado en citas débiles (E1, E7, E8) | SIM-PIMS-06 establece los objetivos y el plan detallado con todas las características requeridas, encontrándose documentados y comunicados. |
| S-06 | 7.2 | N | O | no | no | Revisar: O apoyado en citas débiles (E1) | SIM-PIMS-07 determina la competencia y acciones formativas, pero SIM-PIMS-07 §3 indica contradicciones respecto a la evaluación de la eficacia de las acciones d |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 establece las reglas de creación y actualización, pero RG-09 evidencia documentos de evidencia vigentes sin aprobación formal (SIM-PIMS-05 y SIM- |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | — | SIM-PIMS-26 §2 muestra celdas vacías («—») en el plazo de conservación de la bolsa de trabajo, contradiciendo el requisito, y §1 solo muestra el propósito. |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 §2 prevé canales, pero la prueba sobre registros RG-08 evidencia que en solicitudes de acceso (ej. ARCO-2026-0003) no se entrega copia de los datos  |
| S-10 | A.3.11 | N | O | no | no | — | SIM-PIMS-11 §3 detalla canales de reporte, pero SIM-PIMS-11 §1 y SIM-PIMS-03 §2 no contienen las citas literales indicadas en la observación. |
| S-11 | 9.2.2 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E6) | SIM-PIMS-12, SIM-PIMS-17 y SIM-PIMS-18 detallan el programa de auditoría con la frecuencia, métodos, responsabilidades, informes, objetivos, alcance, criterios  |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 §3 detalla la mayoría de entradas de la revisión por la dirección (acciones previas, cuestiones externas e internas, desempeño, no conformidades, me |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 registra las no conformidades, reacciones, causas, análisis de similitud, acciones y cambios al PIMS, pero omite el elemento E6 (la revisión de la e |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2, §3 y §4 determinan las comunicaciones internas y externas del PIMS indicando qué, cuándo, a quién y cómo se comunica. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-09 §2 define el proceso, pero RG-01 registra excepciones en el registro de consentimientos (A.1.2.5 E2). |
| S-16 | A.1.2.6 | N | N | sí | sí | — | SIM-PIMS-04 §2 define la evaluación de nuevos tratamientos, pero RG-03 muestra que el activo ACT-SRV-003 no cuenta con evaluación (A.1.2.6 E1). |
| S-17 | 9.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-06 y SIM-PIMS-32 definen los elementos de medición, métodos, periodicidad y registro documentado para evaluar el desempeño y la eficacia del PIMS. |

**Solo con la primera pasada del modelo:** 9 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | N | 1.ª pasada + ajuste del verificador: E2 sin cita verificable → «Falta» |
| S-02 | 5.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E4, E5 con cita débil → como máximo O |
| S-03 | 5.3 | Conforme | N | 2.ª pasada + ajuste del verificador: E3 sin cita verificable → «Falta» |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E7, E8 con cita débil → como máximo O |
| S-06 | 7.2 | O | O | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | O | N | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | O | 2.ª pasada |
| S-11 | 9.2.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E6 con cita débil → como máximo O |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | N | N | 1.ª pasada |
| S-14 | 7.4 | Conforme | Conforme | 1.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | N | N | 1.ª pasada |
| S-17 | 9.1 | Conforme | Conforme | 2.ª pasada |

**Detectados:** 11 de 17 · **Clasificación exacta:** 11 de 17 · **No detectados pero con alerta para el revisor:** 3 de 6

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (O): SIM-PIMS-01 §6 define los procesos y su alcance, considerando las cuestiones y los requisitos exigidos, y se encuentra documentado como información controlada.
- **5.1** (O): SIM-PIMS-02, SIM-PIMS-03 y SIM-PIMS-13 demuestran el compromiso de la alta dirección, la integración en procesos, los recursos, la comunicación y el apoyo a los roles de dirección y mejora continua.
- **7.5.3** (N): SIM-PIMS-08 §4 cubre el control de disponibilidad, protección, almacenamiento, cambios y conservación, pero omite la identificación y control de los documentos de origen externo.
- **8.1** (O): SIM-PIMS-01, SIM-PIMS-03, SIM-PIMS-04, SIM-PIMS-30 y SIM-PIMS-23 planifican y controlan los procesos, cambios y servicios externos, pero SIM-PIMS-23 §2 y SIM-PIMS-33 §2 evidencian que el proveedor de 
- **8.3** (N): SIM-PIMS-05 §1 indica que el plan de tratamiento de riesgos del periodo 2026 se encuentra pendiente de aprobación formal por parte del CPSI, incumpliendo la implementación planificada.
- **A.1.2.4** (N): SIM-PIMS-09 §2 documenta cuándo se requiere consentimiento, pero la prueba sobre registros RG-01 muestra excepciones con consentimientos sin evidencia del otorgamiento (A.1.2.4 E3).
- **A.1.3.5** (O): SIM-PIMS-10 §5 y RG-02 evidencian el mecanismo de retiro de consentimiento, pero no se detalla un mecanismo específico para modificarlo.
- **A.1.4.2** (O): SIM-PIMS-02 §3 establece el principio de proporcionalidad, pero SIM-PIMS-05 §5 no incluye el texto citado anteriormente en la observación.
- **A.1.4.3** (O): SIM-PIMS-02 §3 define el principio de legalidad y finalidad, pero SIM-PIMS-05 §5 no contiene el texto citado en la observación para el control.
- **A.1.4.4** (O): SIM-PIMS-02 §3 menciona el principio de calidad, pero SIM-PIMS-05 §5 no incluye el texto citado sobre el control A.1.4.4.
- **A.1.4.6** (O): SIM-PIMS-26 §1 detalla el propósito general del documento pero no contiene las citas literales indicadas para E1 y E2.
- **A.1.4.10** (O): SIM-PIMS-05 §3 identifica el riesgo R-05 y menciona el control, pero §5 no contiene la cita literal del control A.1.4.10.
- **A.2.4.2** (O): SIM-PIMS-26 §4 define el plazo de 30 días y la purga mensual de la OTI, pero no detalla un procedimiento documentado específico para archivos temporales de encargos.
- **A.2.4.3** (O): SIM-PIMS-23 §4 indica que se devuelven resultados y se borra en 30 días, pero no evidencia que esta política esté a disposición del cliente.
- **A.3.4** (O): SIM-PIMS-03 §3 describe la comunicación de los roles, pero §1 muestra únicamente el propósito del documento y no contiene el texto anterior.
- **A.3.5** (O): SIM-PIMS-01 establece niveles de clasificación en los documentos del PIMS y la separación de tratamientos por roles, pero no detalla un esquema formal de clasificación de información que considere los
- **A.3.7** (O): SIM-PIMS-23 registra encargados, corresponsables y convenios, pero la transferencia al proveedor de aulas virtuales opera temporalmente sin contrato firmado (ENC-02).
- **A.3.9** (N): SIM-PIMS-03 menciona los perfiles en la plataforma PIMS, pero no detalla un procedimiento documentado para otorgar, revisar, modificar y retirar accesos conforme a una política específica.
- **A.3.10** (N): SIM-PIMS-05 incluye el control para mitigar riesgos con proveedores, pero el proveedor de aulas virtuales (ENC-02) se encuentra con el contrato de encargo pendiente de firma.
- **A.3.13** (O): SIM-PIMS-33 §2 y §3 describen el cumplimiento y la actualización, pero §1 solo contiene el propósito del documento y no la cita indicada.
- **A.3.14** (O): SIM-PIMS-05 menciona la protección de registros como medida frente al riesgo R-02, pero se detectó que las fichas físicas en Bienestar se hallaban en un armario sin llave (NC-2026-03).
- **A.3.17** (O): SIM-PIMS-07 §2 y §4 detallan perfiles y campañas, pero §1 muestra solo el propósito del documento sin contener la cita indicada.
- **A.3.18** (N): SIM-PIMS-02 §2 menciona la aplicación de la política al personal y proveedores; no contiene evidencia de la identificación, revisión regular ni firma de acuerdos de confidencialidad.
- **A.3.22** (N): SIM-PIMS-29 §3 menciona inventario de equipos portátiles para el riesgo R-24, pero no detalla medidas concretas de protección de datos en dispositivos de usuario.
- **A.3.24** (N): SIM-PIMS-08 §4 indica la existencia de copias de seguridad diarias, pero no aporta evidencia de que se prueben con regularidad.
- **A.3.25** (N): SIM-PIMS-08 §4 y §5 describen la generación y protección de registros mediante bitácoras de seguridad, mas no se evidencia su análisis sistemático.
- **A.3.26** (N): SIM-PIMS-05 §3 menciona el control A.3.26 y un avance del 75% en la mitigación del riesgo R-05 (envío cifrado), sin evidenciar la definición formal de reglas de criptografía ni la gestión de claves.

## 3. Distribución de resultados

N: 22, Conforme: 41, O: 23, SIM-PIMS-30 §6 detalla los cambios planificados al PIMS evaluando su propósito, consecuencias, condiciones, recursos y responsabilidades.: 1, Falta evidencia: 1, Sin evidencia: 20
