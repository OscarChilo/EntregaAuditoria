# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion10_20261209-170738_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | O | sí | no | — | SIM-PIMS-01 §2-4 define las cuestiones externas e internas, los roles y la separación de tratamientos, pero el elemento sobre el cambio climático no cuenta con  |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 §4 establece los compromisos pero omite el compromiso explícito de mejora continua del PIMS (E4) tras la simplificación de redacción de la versión 3 |
| S-03 | 5.3 | N (o O) | O | sí | no | — | SIM-PIMS-03 §2 asigna la responsabilidad específica de asegurar el cumplimiento de la norma a la jefa de la OPDP, y la comunicación de responsabilidades (§3), p |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §6 detalla el plan de tratamiento e incluye la declaración de aplicabilidad, pero el requisito E7 resulta contradicho/incumplido debido a que el pla |
| S-05 | 6.2 | O (o N) | Conforme | no | no | — | SIM-PIMS-06 establece formalmente los objetivos de privacidad anuales con características de medición, coherencia, consideración de requisitos, comunicación, ac |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 §2-§3 y SIM-PIMS-31 determinan la competencia y conservan registros, pero SIM-PIMS-07 §3 indica explícitamente que no se evalúa la eficacia de las a |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 establece los controles de identificación, formato, revisión y aprobación para la creación y actualización de documentos. |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | — | SIM-PIMS-26 §2 define los plazos de conservación, pero la prueba sobre registros [RG-05] muestra una excepción en el activo ACT-INF-005 (Bolsa de trabajo) que c |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 establece el canal de solicitud; no obstante, la prueba sobre registros RG-08 demuestra que ante solicitudes de acceso con pedido de copia solo se i |
| S-10 | A.3.11 | N | Conforme | no | no | — | SIM-PIMS-11 define, establece y comunica el proceso, los roles y las responsabilidades para la gestión de incidentes. |
| S-11 | 9.2.2 | N | O | no | no | — | SIM-PIMS-12 establece el programa de auditoría y sus contenidos mínimos, pero la asignación de la Jefa de la OPDP como auditor líder vulnera la independencia al |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 detalla las entradas de la revisión por la dirección, pero omite el elemento correspondiente a los cambios en las necesidades y expectativas de las  |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 documenta el registro de no conformidades, análisis de causas y acciones correctivas, pero las filas de verificación de eficacia se encuentran vacía |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2-§4 establece de forma estructurada las comunicaciones internas, de auditoría y externas del PIMS indicando qué, cuándo, a quién y cómo. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-24 §3 define los avisos y consentimientos; sin embargo, las pruebas sobre registros RG-01 revelan que no se registró adecuadamente el consentimiento en |
| S-16 | A.1.2.6 | N | N | sí | sí | — | SIM-PIMS-04 §2 define cuándo se evalúa y SIM-PIMS-09 §2 describe los tratamientos; sin embargo, la prueba sobre registros RG-03 evidencia que el activo ACT-SRV- |
| S-17 | 9.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-06 §2 y §3 define los objetivos, indicadores, métodos y frecuencias de medición, respaldado por el registro SIM-PIMS-32 y la evaluación del CPSI. |

**Solo con la primera pasada del modelo:** 9 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | O | 2.ª pasada |
| S-02 | 5.2 | N | N | 1.ª pasada |
| S-03 | 5.3 | O | O | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | Conforme | 1.ª pasada |
| S-06 | 7.2 | N | N | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | O | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 1.ª pasada |
| S-11 | 9.2.2 | O | O | 1.ª pasada |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | N | N | 1.ª pasada |
| S-14 | 7.4 | Conforme | Conforme | 1.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | N | N | 1.ª pasada |
| S-17 | 9.1 | Conforme | Conforme | 1.ª pasada |

**Detectados:** 11 de 17 · **Clasificación exacta:** 8 de 17 · **No detectados pero con alerta para el revisor:** 0 de 6

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **5.1** (N): SIM-PIMS-02 §4 establece los compromisos de la alta dirección, pero el requisito 5.1 exige demostrar la promoción de la mejora continua (E7), aspecto que no se evidencia explícitamente en los compromi
- **7.5.3** (O): SIM-PIMS-08 §4 regula la disponibilidad, protección, distribución, almacenamiento, control de cambios, conservación y documentos externos, pero el documento se encuentra en estado de borrador («Versió
- **8.1** (O): SIM-PIMS-01, SIM-PIMS-09, SIM-PIMS-23 y SIM-PIMS-30 planifican, implementan y controlan los procesos; sin embargo, se constata una debilidad respecto al control de procesos externos ya que el proveedo
- **8.3** (N): SIM-PIMS-29 registra el tratamiento de los riesgos, pero SIM-PIMS-05 §1 indica que el plan de tratamiento de riesgos de privacidad se encuentra pendiente de aprobación por el CPSI y con varios riesgos
- **10.1** (O): SIM-PIMS-13 §5 evidencia acciones de mejora continua, aunque la eficacia del PIMS se reporta de manera parcial debido al incumplimiento de objetivos.
- **A.1.2.4** (N): SIM-PIMS-09 §2 y SIM-PIMS-24 §3 documentan los tratamientos que requieren consentimiento; sin embargo, las pruebas sobre registros RG-01 muestran excepciones donde no se adjuntó el formulario firmado.
- **A.1.3.3** (O): SIM-PIMS-24 §1-2 detalla el contenido mínimo y el momento de entrega de los avisos de privacidad, pero el aviso AV-06 de la bolsa de trabajo omite el plazo de conservación.
- **A.1.3.5** (O): SIM-PIMS-10 y el registro RG-02 evidencian mecanismos para el retiro de consentimiento; sin embargo, no se detalla un mecanismo específico para su modificación.
- **A.1.4.4** (N): SIM-PIMS-02 §3 menciona el principio de calidad, pero no se documenta un aseguramiento formal durante todo el ciclo de vida en el registro de tratamientos.
- **A.1.4.6** (N): SIM-PIMS-05 §3 y SIM-PIMS-26 §1 establecen la obligación y los procedimientos documentados para eliminar o anonimizar los datos cuando ya no son necesarios.
- **A.1.4.10** (N): SIM-PIMS-29 §3 y SIM-PIMS-05 §3 documentan los controles específicos de transmisión mediante cifrado TLS y responsabilidades técnicas asignadas.
- **A.2.4.2** (O): SIM-PIMS-26 §4 define el plazo de eliminación de archivos temporales (30 días), pero no describe un procedimiento documentado específico para su supresión.
- **A.2.4.3** (O): SIM-PIMS-23 §4 indica que los datos se devuelven o eliminan según los convenios, pero no evidencia que dicha política se ponga a disposición del cliente.
- **A.3.7** (O): SIM-PIMS-33 e ID R-10 referencian reglas y acuerdos de transferencia para el Centro de Idiomas, pero los documentos omiten un procedimiento general e integral que cubra todos los medios dentro y fuera
- **A.3.9** (N): SIM-PIMS-05 menciona las reglas de control de acceso, pero el documento SIM-PIMS-03 no describe de manera integral el otorgamiento, revisión, modificación y retiro de accesos.
- **A.3.10** (O): SIM-PIMS-05 §3 y SIM-PIMS-23 §2 identifican requisitos acordados con proveedores, pero el proveedor B de aulas virtuales opera con el contrato en trámite y sin concluir, evidenciando un incumplimiento
- **A.3.23** (O): SIM-PIMS-05 §3 y SIM-PIMS-14 §2 (NC-2026-01) evidencian la implementación del doble factor en el sistema académico, pero no se detallan procedimientos ni tecnologías de autenticación segura asociados 
- **A.3.24** (O): SIM-PIMS-08 §4 menciona que los archivos se guardan con copia de seguridad diaria, pero no se aporta evidencia documental sobre las pruebas regulares de dichas copias.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 documentan la generación y protección de registros de actividad en la plataforma PIMS, sin embargo, no se evidencia el análisis formal y regular de dichos registros, excepciones y 
- **A.3.26** (O): SIM-PIMS-29 §3 menciona el uso de TLS en el correo institucional como medida de cifrado, pero no existen documentos que definan reglas integrales de uso de criptografía ni de gestión de claves.

## 3. Distribución de resultados

O: 18, Conforme: 46, N: 17, Sin evidencia: 27
