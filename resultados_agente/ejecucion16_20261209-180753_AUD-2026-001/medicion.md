# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion16_20261209-180753_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | Obligaciones de información, consentimiento y atención de derechos" [SIM-PIMS-01 §2] · E2 Falta [SIM-PIMS-01 §2] · E3 Respalda ← "- Responsable del tratamiento: para los datos de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes, porque la Universidad decide las finalidades y los medios. - Encargado del tratamiento: cuando el Centro de Idiomas procesa resultados de exámenes por encargo de instituciones educativas en convenio, que deciden las finalidades." [SIM-PIMS-01 §4] · E4 Respalda ← "Cuando actúa en ambos roles, cada uno se gestiona por separado: los tratamientos como responsable siguen los controles de la Tabla A.1, y los tratamientos como encargado, los de la Tabla A.2 de ISO/IEC 27701:2025. El registro de actividades de tratamiento (SIM-PIMS-09) indica el rol en cada caso." [SIM-PIMS-01 §4] | no | no | — | Conforme |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 establece la política de privacidad, sus compromisos, difusión y disponibilidad pública e interna. Sin embargo, en el compromiso de mejora continua  |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2 y §3 y SIM-PIMS-15 §4 documentan la asignación y comunicación de responsabilidades y autoridades, incluyendo específicamente al responsable de as |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §6 indica que el plan de tratamiento se presentó al CPSI pero la firma de los dueños de riesgo y la aceptación del riesgo residual están pendientes  |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E4) / Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-06 define los objetivos de privacidad 2026, su coherencia, indicadores medibles, seguimiento, comunicación y planificación detallada para lograrlos. |
| S-06 | 7.2 | N | O | no | no | Revisar: O apoyado en citas débiles (E1, E5) | SIM-PIMS-07 y SIM-PIMS-31 determinan las competencias, perfiles y registros de formación. No obstante, SIM-PIMS-07 §3 establece explícitamente que en 2026 no se |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 define las reglas de creación y actualización; sin embargo, RG-09 muestra que los documentos SIM-PIMS-05 y SIM-PIMS-08 de evidencia se encuentran |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | — | SIM-PIMS-26 §2 fija los plazos de conservación por activo; sin embargo, el registro RG-05 evidencia que el activo ACT-INF-005 carece de plazo definido. |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 §2 define el canal de solicitud, pero la prueba sobre registros RG-08 evidencia que ante solicitudes de copia de datos en derechos de acceso, se inf |
| S-10 | A.3.11 | N | Conforme | no | no | Revisar: Conforme apoyado en citas débiles (E2) | SIM-PIMS-11 §1, §3 y su encabezado documentan el proceso, roles, establecimiento y comunicación de la gestión de incidentes aprobados por el CPSI. |
| S-11 | 9.2.2 | N | N | sí | sí | — | SIM-PIMS-12 §2-4 detalla el programa de auditoría con frecuencia, objetivos, criterios, alcance y responsabilidades, pero carece de información documentada de l |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 §3 incluye la mayoría de entradas exigidas para la revisión por la dirección, pero omite explícitamente los cambios en las necesidades y expectativa |
| S-13 | 10.2 | N | N | sí | sí | Revisar: O apoyado en citas débiles (E9) | SIM-PIMS-14 registra las no conformidades, análisis de causas y acciones correctivas. Sin embargo, la verificación de eficacia de los hallazgos de auditoría ant |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2-4 determina los temas, momentos, destinatarios y medios de las comunicaciones internas y externas del PIMS. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-24 §3 define los avisos y consentimientos, pero la prueba sobre registros RG-01 evidencia que se registraron consentimientos presenciales por teléfono  |
| S-16 | A.1.2.6 | N | N | sí | sí | — | SIM-PIMS-04 §2 e Y Anexo 1 prevén la EIPD, pero la prueba sobre registros RG-03 y RG-04 revela que el activo ACT-SRV-003 (Telepsicología) no cuenta con la evalu |
| S-17 | 9.1 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3, E5) | SIM-PIMS-06 y SIM-PIMS-32 determinan los parámetros de seguimiento, métodos, frecuencia, análisis y conservación de resultados, evaluados por el CPSI y la alta  |

**Solo con la primera pasada del modelo:** 7 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Obligaciones de información, consentimiento y atención de derechos" [SIM-PIMS-01 §2] · E2 Falta [SIM-PIMS-01 §2] · E3 Respalda ← "- Responsable del tratamiento: para los datos de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes, porque la Universidad decide las finalidades y los medios. - Encargado del tratamiento: cuando el Centro de Idiomas procesa resultados de exámenes por encargo de instituciones educativas en convenio, que deciden las finalidades." [SIM-PIMS-01 §4] · E4 Respalda ← "Cuando actúa en ambos roles, cada uno se gestiona por separado: los tratamientos como responsable siguen los controles de la Tabla A.1, y los tratamientos como encargado, los de la Tabla A.2 de ISO/IEC 27701:2025. El registro de actividades de tratamiento (SIM-PIMS-09) indica el rol en cada caso." [SIM-PIMS-01 §4] | Obligaciones de información, consentimiento y atención de derechos" [SIM-PIMS-01 §2] · E2 Falta [SIM-PIMS-01 §2] · E3 Respalda ← "- Responsable del tratamiento: para los datos de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes, porque la Universidad decide las finalidades y los medios. - Encargado del tratamiento: cuando el Centro de Idiomas procesa resultados de exámenes por encargo de instituciones educativas en convenio, que deciden las finalidades." [SIM-PIMS-01 §4] · E4 Respalda ← "Cuando actúa en ambos roles, cada uno se gestiona por separado: los tratamientos como responsable siguen los controles de la Tabla A.1, y los tratamientos como encargado, los de la Tabla A.2 de ISO/IEC 27701:2025. El registro de actividades de tratamiento (SIM-PIMS-09) indica el rol en cada caso." [SIM-PIMS-01 §4] | 1.ª pasada |
| S-02 | 5.2 | Conforme | N | 2.ª pasada |
| S-03 | 5.3 | Conforme | Conforme | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E4 sin cita verificable → «Falta» |
| S-06 | 7.2 | O | O | 2.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | O | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 2.ª pasada |
| S-11 | 9.2.2 | N | N | 1.ª pasada |
| S-12 | 9.3.2 | O | N | 1.ª pasada + ajuste del verificador: E7 sin cita verificable → «Falta» |
| S-13 | 10.2 | O | N | 2.ª pasada + ajuste del verificador: E6, E8 sin cita verificable → «Falta»; E9 con cita débil → como máximo O |
| S-14 | 7.4 | Conforme | Conforme | 1.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | N | N | 1.ª pasada |
| S-17 | 9.1 | Conforme | N | 2.ª pasada + ajuste del verificador: E3, E5 sin cita verificable → «Falta» |

**Detectados:** 12 de 17 · **Clasificación exacta:** 10 de 17 · **No detectados pero con alerta para el revisor:** 2 de 5

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (N): SIM-PIMS-01 §6 define los límites y la aplicabilidad del PIMS considerando las cuestiones y partes interesadas. No obstante, el procedimiento de control documental SIM-PIMS-08 §3 se encuentra en estad
- **7.5.3** (O): SIM-PIMS-08 §4 establece los controles de disponibilidad, protección, distribución, almacenamiento, control de cambios, conservación y documentos externos; RG-09 evidencia que dos documentos clave de 
- **8.1** (O): Se planifican y controlan los procesos del PIMS, cambios y proveedores. Sin embargo, el procedimiento de control documental SIM-PIMS-08 se encuentra en borrador, y existen contratos de encargo pendien
- **8.3** (N): SIM-PIMS-05 §2 documenta la ejecución del tratamiento de riesgos y SIM-PIMS-05 indica que el plan de tratamiento se encuentra presentado al CPSI pero pendiente de aprobación formal, lo que contradice 
- **9.2.1** (N): SIM-PIMS-12 establece el programa anual de auditorías internas para verificar la conformidad con los requisitos propios y de la norma, así como su implementación y mantenimiento eficaz.
- **A.1.2.3** (N): SIM-PIMS-09 y SIM-PIMS-33 determinan y documentan la base legal de cada actividad de tratamiento vinculada a sus finalidades, respaldando la capacidad de demostrar cumplimiento.
- **A.1.2.4** (O): SIM-PIMS-09 §2 y SIM-PIMS-24 §3 documentan el proceso y cuándo se requiere el consentimiento; sin embargo, la prueba sobre registros RG-01 muestra excepciones de consentimientos vigentes sin evidencia
- **A.1.3.2** (N): SIM-PIMS-09, SIM-PIMS-10 y SIM-PIMS-02 documentan las obligaciones con los titulares y ofrecen medios efectivos y puntos de contacto actualizados para hacerlas valer.
- **A.1.3.3** (O): SIM-PIMS-24 determina y documenta de manera detallada el contenido de la información entregada a los titulares y el momento preciso de su puesta a disposición.
- **A.1.3.4** (N): SIM-PIMS-09 §2 y SIM-PIMS-24 §1 definen el responsable, la descripción del tratamiento y el acceso a los avisos de privacidad.
- **A.1.3.5** (O): SIM-PIMS-10 §5 y la prueba RG-02 demuestran el mecanismo de retiro de consentimiento; no obstante, el documento omite detallar un mecanismo específico para la modificación de este.
- **A.1.4.2** (O): SIM-PIMS-02 §3 establece el principio de proporcionalidad en la recolección; la declaración de aplicabilidad (SIM-PIMS-05 §5) omite documentar los mecanismos específicos de limitación de recolección.
- **A.1.4.3** (O): SIM-PIMS-02 §1 limita las finalidades del tratamiento a la misión institucional; sin embargo, no se documentan en SIM-PIMS-05 §5 los mecanismos específicos para asegurar que el tratamiento se mantenga
- **A.1.4.4** (O): SIM-PIMS-02 §3 menciona el compromiso de mantener los datos exactos y actualizados; no obstante, la declaración de aplicabilidad (SIM-PIMS-05 §5) no documenta los procedimientos o aseguramientos aplic
- **A.1.4.6** (O): SIM-PIMS-26 §1 y §2 establecen la eliminación de datos y los métodos; sin embargo, el registro RG-05 muestra que el activo ACT-INF-005 no tiene definido plazo ni método de eliminación.
- **A.1.4.9** (O): SIM-PIMS-26 documenta los mecanismos de eliminación; no obstante, el registro RG-05 muestra que falta definir el método para el activo ACT-INF-005.
- **A.1.4.10** (O): SIM-PIMS-29 §3 menciona el uso de TLS para el correo institucional como control de transmisión; sin embargo, SIM-PIMS-05 §5 carece de una documentación formal y exhaustiva de todos los controles aplic
- **A.1.5.4** (N): El registro RG-07 detalla 12 operaciones de transferencia y divulgación con sus respectivos datos, destinatarios, bases y responsables sin excepciones.
- **A.2.4.3** (N): SIM-PIMS-23 §4 contempla la devolución o eliminación en los convenios, pero no evidencia que la política correspondiente se encuentre disponible para el cliente.
- **A.2.5.5** (N): SIM-PIMS-17 §4 establece la comunicación formal de solicitudes e incidentes de divulgación mediante oficio y correo institucional.
- **A.3.7** (N): SIM-PIMS-23 §4 regula parcialmente los acuerdos de transferencia mediante convenios, pero SIM-PIMS-17 no cubre de forma integral todos los medios de transferencia interna y externa (A.3.7 E1, E2).
- **A.3.10** (N): SIM-PIMS-23 §5 e historial de convenios establecen la exigencia de contratos de encargo con los controles del Anexo A acordados según la relación.
- **A.3.17** (N): SIM-PIMS-07 §1, §2 y §4 detallan el programa de formación, competencias específicas por función y actualizaciones periódicas mediante campañas.
- **A.3.23** (N): SIM-PIMS-05 §5 declara aplicable el control de autenticación segura (doble factor) para mitigar el riesgo R-01.

## 3. Distribución de resultados

Obligaciones de información, consentimiento y atención de derechos" [SIM-PIMS-01 §2] · E2 Falta [SIM-PIMS-01 §2] · E3 Respalda ← "- Responsable del tratamiento: para los datos de postulantes, estudiantes, egresados, docentes, personal administrativo y visitantes, porque la Universidad decide las finalidades y los medios. - Encargado del tratamiento: cuando el Centro de Idiomas procesa resultados de exámenes por encargo de instituciones educativas en convenio, que deciden las finalidades." [SIM-PIMS-01 §4] · E4 Respalda ← "Cuando actúa en ambos roles, cada uno se gestiona por separado: los tratamientos como responsable siguen los controles de la Tabla A.1, y los tratamientos como encargado, los de la Tabla A.2 de ISO/IEC 27701:2025. El registro de actividades de tratamiento (SIM-PIMS-09) indica el rol en cada caso." [SIM-PIMS-01 §4]: 1, Conforme: 36, N: 25, SIM-PIMS-30 §1, §3 y §6 establecen la planificación formal de los cambios al PIMS, incluyendo propósito, consecuencias, condiciones y responsabilidades.: 1, O: 14, M: 2, Sin evidencia: 28, Proveedor de la plataforma (encargado): 1
