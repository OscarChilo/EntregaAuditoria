# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion13_20261209-174002_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | N | sí | sí | — | SIM-PIMS-01 §2 y §4 identifican las cuestiones externas e internas y los roles de responsable y encargado, pero no determinan si el cambio climático es una cues |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 define el propósito, marco de objetivos, cumplimiento y difusión de la política; sin embargo, no incluye el compromiso de mejora continua del PIMS ( |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2 y §3 asignan y comunican las responsabilidades y autoridades, incluyendo específicamente al oficial de protección de datos personales para asegur |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 describe el plan de tratamiento y la declaración de aplicabilidad, pero el elemento E7 se encuentra contradicho al indicar que la firma de los dueño |
| S-05 | 6.2 | O (o N) | O | sí | sí | Revisar: Conforme apoyado en citas débiles (E1, E7, E8) | SIM-PIMS-06 establece los objetivos coherentes, medibles, comunicados y respaldados por un plan detallado (qué se hará, recursos, responsable, plazo y evaluació |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 y SIM-PIMS-31 determinan las competencias y conservan registros; no obstante, el elemento E4 está contradictorio, ya que SIM-PIMS-07 §3 declara expr |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 regula la identificación, formato y aprobación, pero el registro RG-09 evidencia documentos vigentes de evidencia en estado de borrador o pendien |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | — | SIM-PIMS-26 §2 detalla los plazos de conservación para la mayoría de activos, pero la base de egresados (ACT-INF-005) no tiene definido un plazo de conservación |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 §2 establece el canal de solicitud, pero la prueba RG-08 evidencia en el caso ARCO-2026-0003 que ante una solicitud de copia de datos solo se inform |
| S-10 | A.3.11 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-11 §1, §3 define el procedimiento, roles y el canal de comunicación y reporte de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: resultado incoherente con sus elementos | SIM-PIMS-12 detalla la frecuencia, métodos, responsabilidades, objetivos, criterios, alcance e informes; sin embargo, designa como auditor líder a la Jefa de la |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 incluye la mayoría de entradas de la revisión por la dirección, pero omite el elemento E3 referente a los cambios en las necesidades y expectativas  |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 §2 registra las no conformidades, su análisis de causas, corrección y acciones correctivas; no incluye la verificación de eficacia de las acciones c |
| S-14 | 7.4 | N (o O) | O | sí | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-17 determina detalladamente qué comunicar, cuándo, a quién y cómo tanto para asuntos internos como externos. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-09 §2 define el requisito de consentimiento, pero la prueba RG-01 evidencia 4 registros sin respaldo documental (excepciones C-017, C-020, C-022, C-024 |
| S-16 | A.1.2.6 | N | O | no | no | — | RG-03 evalúa los activos, pero muestra la excepción de ACT-SRV-003 sin evaluación y ACT-SRV-001 con riesgo residual no aceptable. |
| S-17 | 9.1 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3) / Revisar: Conforme apoyado en citas débiles (E2, E5) | SIM-PIMS-06, SIM-PIMS-32 y SIM-PIMS-13 determinan qué se mide, métodos válidos, frecuencias, análisis y la evaluación documentada del desempeño y eficacia. |

**Solo con la primera pasada del modelo:** 7 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | N | 2.ª pasada |
| S-02 | 5.2 | O | N | 2.ª pasada |
| S-03 | 5.3 | Conforme | Conforme | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E7, E8 con cita débil → como máximo O |
| S-06 | 7.2 | O | N | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | O | N | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | O | 2.ª pasada + ajuste del verificador: E1 con cita débil → como máximo O |
| S-11 | 9.2.2 | N | N | 2.ª pasada |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | O | N | 2.ª pasada |
| S-14 | 7.4 | Conforme | O | 2.ª pasada + ajuste del verificador: E1 con cita débil → como máximo O |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | O | O | 1.ª pasada |
| S-17 | 9.1 | Conforme | N | 2.ª pasada + ajuste del verificador: E3 sin cita verificable → «Falta»; E2 con cita débil → como máximo O |

**Detectados:** 14 de 17 · **Clasificación exacta:** 13 de 17 · **No detectados pero con alerta para el revisor:** 1 de 3

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (O): SIM-PIMS-01 §6 define los límites, la aplicabilidad considerando el contexto y los requisitos, incluye el tratamiento de datos personales y está disponible como información documentada.
- **5.1** (O): SIM-PIMS-02 y SIM-PIMS-03 establecen la política, los recursos, la integración y las responsabilidades directivas; sin embargo, no hay evidencia explícita de la dirección y apoyo directo a las persona
- **7.5.3** (O): SIM-PIMS-08 §4 establece los controles de disponibilidad, protección, almacenamiento, cambios, conservación y documentos externos; sin embargo, RG-09 evidencia que SIM-PIMS-08 se encuentra en estado d
- **8.1** (N): SIM-PIMS-01, 05, 23 y 30 planifican e implementan los procesos y controles externos; sin embargo, SIM-PIMS-05 se encuentra en estado «pendiente de aprobación» por el CPSI al corte.
- **8.3** (N): SIM-PIMS-05 y SIM-PIMS-14 demuestran la implementación en curso del plan de tratamiento de riesgos y la conservación de sus resultados.
- **A.1.2.4** (N): SIM-PIMS-09 y SIM-PIMS-24 indican cuándo y cómo se obtiene el consentimiento, pero la prueba sobre registros RG-01 muestra excepciones («C-017, C-020, C-022, C-024 ... Registrado por teléfono; el form
- **A.1.3.3** (N): SIM-PIMS-24 §2 detalla el contenido mínimo de la información a entregar, pero no demuestra en qué momento o frecuencia exacta se entrega a los titulares (E2).
- **A.1.3.4** (N): SIM-PIMS-02 y SIM-PIMS-09 identifican al responsable y los tratamientos, pero SIM-PIMS-24 no demuestra la accesibilidad y claridad de la información para el titular (E3).
- **A.1.3.5** (O): RG-02 demuestra la operación de retiros de consentimiento, pero los documentos de procedimiento (SIM-PIMS-10) omiten un mecanismo explícito para la modificación del consentimiento.
- **A.1.4.6** (O): SIM-PIMS-26 §2 establece la tabla de conservación y eliminaciones, pero la fila ACT-INF-005 carece de un plazo o criterio definido de eliminación («—») [SIM-PIMS-26 §2].
- **A.2.4.3** (O): SIM-PIMS-23 §4 señala la capacidad de devolver o borrar los datos en los convenios, pero no acredita que dicha política se ponga a disposición del cliente.
- **A.2.5.8** (O): SIM-PIMS-23 §4 registra formalmente que los subcontratistas de los servicios en convenio (Centro de Idiomas) no son utilizados («Ninguno»).
- **A.3.7** (O): SIM-PIMS-01 y SIM-PIMS-09 abordan las transferencias y roles, pero falta evidenciar reglas o procedimientos que cubran todos los medios dentro y fuera de la organización de forma integral.
- **A.3.9** (N): SIM-PIMS-03 y la documentación del PIMS establecen la gestión integral y normada de los derechos de acceso del personal.
- **A.3.10** (N): SIM-PIMS-23 y SIM-PIMS-05 establecen los requisitos con proveedores, aunque se registra un trámite pendiente en curso (ENC-02).
- **A.3.13** (N): SIM-PIMS-33 §1, §3 identifica los requisitos aplicables, el enfoque de cumplimiento y su frecuencia de revisión.
- **A.3.14** (N): SIM-PIMS-08 §2 indica dónde se mantiene la lista maestra, pero el documento no detalla las medidas de protección de los registros contra pérdida, destrucción, falsificación, acceso y divulgación no au
- **A.3.15** (O): SIM-PIMS-12 §1, §2 establece las auditorías internas independientes a intervalos planificados y ante cambios o incidentes.
- **A.3.17** (N): SIM-PIMS-07 §1, §2 establece el programa y las competencias por perfil; sin embargo, no detalla las actualizaciones periódicas de políticas y procedimientos en el documento (A.3.17 E2).
- **A.3.26** (N): SIM-PIMS-05 §3 menciona el control A.3.26 en relación con el riesgo R-05, pero no detalla ni define explícitamente las reglas de uso de criptografía ni la gestión de claves (A.3.26 E2).

## 3. Distribución de resultados

N: 25, Conforme: 42, O: 15, Sin evidencia: 25, M: 1
