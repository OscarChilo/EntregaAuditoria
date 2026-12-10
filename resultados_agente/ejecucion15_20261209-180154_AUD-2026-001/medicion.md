# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion15_20261209-180154_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | N | sí | sí | — | SIM-PIMS-01 §2-§4 determina las cuestiones externas e internas, el rol de responsable y encargado, y la separación de controles; sin embargo, no incluye la dete |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 establece y difunde la política de privacidad, pero la versión vigente eliminó el compromiso explícito de mejora continua del PIMS en el texto de su |
| S-03 | 5.3 | N (o O) | N | sí | sí | — | SIM-PIMS-03 asigna roles y responsabilidades generales y la primera específica, pero el rol encargado de informar a la alta dirección sobre el desempeño del PIM |
| S-04 | 6.1.3 | N | N | sí | sí | Revisar: resultado incoherente con sus elementos | SIM-PIMS-05 §3-§6 define y aplica el proceso de tratamiento de riesgos, programa de seguridad, Anexo A y B, y conservación; sin embargo, el plan se encuentra pe |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E7) / Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-06 §1-§4 establece objetivos coherentes, medibles, con requisitos aplicables, seguimiento, comunicación, actualización, disponibilidad documentada y pl |
| S-06 | 7.2 | N | O | no | no | Revisar: O apoyado en citas débiles (E1) | SIM-PIMS-07 §1-§6 determina competencias, perfiles y acciones de formación; sin embargo, contradice la evaluación de la eficacia de las acciones al indicar expl |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 describe las reglas de identificación y formato; sin embargo, [RG-09] evidencia que SIM-PIMS-05 se encuentra pendiente de aprobación y SIM-PIMS-0 |
| S-08 | A.1.4.8 | N (o O) | —" [RG-05] · E2 Falta [SIM-PIMS-26 §2] | no | no | — | N |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 regula las solicitudes de acceso, pero el registro de operaciones muestra un caso de acceso donde se denegó la entrega de copia al titular a pesar d |
| S-10 | A.3.11 | N | Conforme | no | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-11 §1, §3 y su tabla de control establecen el proceso, roles y canales de comunicación de incidentes. |
| S-11 | 9.2.2 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E1, E3) | SIM-PIMS-12 §2-§7 y SIM-PIMS-18 §5 planifican y mantienen el programa con frecuencia, métodos, responsabilidades, informes, consideración de resultados previos, |
| S-12 | 9.3.2 | N (o O) | O | sí | no | — | SIM-PIMS-13 §3 incluye la mayoría de entradas de la revisión por la dirección, pero omite los cambios en las necesidades y expectativas de las partes interesada |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 §2 documenta la reacción, análisis de causas, evaluación de similares, acciones implementadas, cambios y conservación de información; sin embargo, n |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2-§4 determina detalladamente qué comunicar, cuándo, a quién y cómo tanto para comunicaciones internas como externas. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-03 y SIM-PIMS-09 definen la obtención del consentimiento, pero la prueba sobre registros muestra excepciones donde no se registró el documento firmado  |
| S-16 | A.1.2.6 | N | sin evaluación" [RG-03] | no | no | — | N |
| S-17 | 9.1 | N (o O) | Conforme | no | no | Revisar: Conforme apoyado en citas débiles (E5) | SIM-PIMS-06 §2-§3 y SIM-PIMS-32 §1 determinan qué se monitorea y mide, métodos, periodicidad, análisis, conservación de resultados y evaluación del desempeño. |

**Solo con la primera pasada del modelo:** 6 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | N | 2.ª pasada |
| S-02 | 5.2 | O | N | 1.ª pasada + ajuste del verificador: E5 sin cita verificable → «Falta» |
| S-03 | 5.3 | N | N | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 2.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E7 sin cita verificable → «Falta» |
| S-06 | 7.2 | O | O | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | —" [RG-05] · E2 Falta [SIM-PIMS-26 §2] | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 2.ª pasada |
| S-11 | 9.2.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E1, E3 con cita débil → como máximo O |
| S-12 | 9.3.2 | O | O | 1.ª pasada |
| S-13 | 10.2 | O | N | 2.ª pasada |
| S-14 | 7.4 | Conforme | Conforme | 2.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | O | sin evaluación" [RG-03] | 2.ª pasada |
| S-17 | 9.1 | Conforme | Conforme | 2.ª pasada |

**Detectados:** 10 de 17 · **Clasificación exacta:** 8 de 17 · **No detectados pero con alerta para el revisor:** 4 de 7

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (N): SIM-PIMS-01 §6 define los límites y aplicabilidad del PIMS considerando el contexto y requisitos, incluye el tratamiento de datos personales y está documentado en el archivo SIM-PIMS-01.
- **7.5.3** (N): SIM-PIMS-08 §4 establece los controles de disponibilidad y protección; no obstante, SIM-PIMS-08 opera como borrador no aprobado y [RG-09] confirma la excepción en su estado de aprobación.
- **8.1** (N): SIM-PIMS-01 y SIM-PIMS-30 planifican los procesos y cambios; no obstante, SIM-PIMS-23 §2 evidencia que el proceso del proveedor de aulas virtuales opera sin el contrato de encargo firmado (HAL-2025-00
- **8.3** (N): SIM-PIMS-05 §1 señala que el plan de tratamiento se encuentra presentado al CPSI pero pendiente de aprobación, lo que impide asegurar su plena implementación formal (8.3 E1).
- **A.1.2.4** (N): SIM-PIMS-09 §2 y SIM-PIMS-24 §3 identifican dónde se requiere y cómo se obtiene el consentimiento, pero la base de datos registra excepciones de consentimientos sin evidencia de otorgamiento [RG-01].
- **A.1.3.5** (O): SIM-PIMS-10 y RG-02 demuestran la existencia de mecanismos para retirar el consentimiento, pero los documentos omiten un mecanismo específico para modificarlo [SIM-PIMS-10].
- **A.1.4.2** (O): SIM-PIMS-02 §3 define la proporcionalidad en la recolección; no se documentan objetivos o mecanismos específicos de limitación para todos los procesos.
- **A.1.4.3** (O): SIM-PIMS-02 §3 establece la limitación por finalidad; falta documentar los mecanismos específicos de limitación del tratamiento.
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece el principio de calidad de datos; no se detalla el aseguramiento documentado durante todo el ciclo de vida.
- **A.2.4.3** (O): SIM-PIMS-23 §4 contempla la devolución o eliminación en los convenios del Centro de Idiomas, pero no acredita que dicha política se ponga a disposición del cliente.
- **A.3.5** (O): SIM-PIMS-01 establece la clasificación general de los documentos y la distinción de roles y controles según ISO/IEC 27701:2025, pero no detalla un esquema explícito de clasificación de la información 
- **A.3.7** (N): SIM-PIMS-17 regula las comunicaciones y transferencias externas e internas, aunque la cobertura de todos los medios y destinatarios específicos es parcial en los procedimientos operativos revisados.
- **A.3.8** (O): SIM-PIMS-05 menciona la gestión de identidades como control para mitigar riesgos, pero no detalla de forma integral el ciclo completo de alta, cambios y baja de identidades en los procedimientos evalu
- **A.3.10** (O): SIM-PIMS-23 y SIM-PIMS-05 establecen la necesidad de acuerdos y contratos de encargo con proveedores, aunque se registra un proveedor clave (ENC-02) con contrato en trámite y pendiente de formalizació
- **A.3.14** (O): SIM-PIMS-08 establece medidas de protección en plataformas digitales y SIM-PIMS-26 contempla la conservación y eliminación segura, pero se han identificado riesgos y no conformidades previas en la cus
- **A.3.17** (O): SIM-PIMS-07 §1, §2 y §4 detallan la formación, concienciación y actualización según la función de cada perfil.
- **A.3.23** (O): SIM-PIMS-05 §5 confirma la aplicación del control A.3.23 para el riesgo R-01, pero no detalla los procedimientos de autenticación segura según las restricciones de acceso en todos los casos.
- **A.3.24** (O): SIM-PIMS-08 §4 indica que los archivos se guardan con copia de seguridad diaria, pero no detalla las pruebas regulares de las mismas.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 registran y protegen las actividades mediante la bitácora de seguridad, pero no documentan el análisis periódico de dichos registros.

## 3. Distribución de resultados

N: 17, Conforme: 47, Simulado en parte: 1, O: 17, sin evaluación" [RG-03]: 1, Falta: 1, —" [RG-05] · E2 Falta [SIM-PIMS-26 §2]: 1, Sin evidencia: 23
