# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion12_20261209-173116_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-01 §2-4 define las cuestiones externas e internas, el presupuesto, los roles de responsable y encargado, y la separación de controles según las Tablas  |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 establece la política de privacidad, su propósito, marco de objetivos, cumplimiento normativo y difusión interna y externa; el texto vigente omite e |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2-3 y SIM-PIMS-15 §4 asignan y comunican las responsabilidades y autoridades, incluyendo asegurar el cumplimiento de la norma e informar sobre el d |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 §6 establece que el plan de tratamiento se presentó al CPSI pero «la firma de los dueños de riesgo y la aceptación del riesgo residual se programaro |
| S-05 | 6.2 | O (o N) | O | sí | sí | Revisar: Conforme apoyado en citas débiles (E1, E7) | SIM-PIMS-06 establece objetivos coherentes, medibles, que consideran requisitos, con seguimiento, comunicados, actualizados, disponibles como información docume |
| S-06 | 7.2 | N | N | sí | sí | Revisar: O apoyado en citas débiles (E5) | SIM-PIMS-07 y SIM-PIMS-31 determinan la competencia, aplican acciones y conservan registros, pero SIM-PIMS-07 §3 indica que no se evalúa si la capacitación mejo |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 §3 define las reglas de identificación y formato, pero el propio documento de procedimiento se encuentra en estado de borrador sin revisión ni aprob |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | — | SIM-PIMS-26 §2 establece plazos de conservación para la mayoría de activos, pero deja sin definir el plazo para la base de egresados y bolsa de trabajo (ACT-INF |
| S-09 | A.1.3.9 | N (o O) | N | sí | sí | — | SIM-PIMS-10 §2 define el canal de solicitud; sin embargo, RG-08 demuestra que ante solicitudes de copia de datos ("El titular pidió copia de sus datos; se le in |
| S-10 | A.3.11 | N | O | no | no | Revisar: Conforme apoyado en citas débiles (E1) | SIM-PIMS-11 §1, §3 y §4 establecen formalmente el proceso, roles, responsabilidades y los mecanismos de comunicación para la gestión de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E2, E3) / Revisar: Conforme apoyado en citas débiles (E6) | SIM-PIMS-12, SIM-PIMS-17 y SIM-PIMS-18 establecen y mantienen un programa de auditoría completo con frecuencia, métodos, responsabilidades, consideraciones de r |
| S-12 | 9.3.2 | N (o O) | N | sí | sí | — | SIM-PIMS-13 §3 omite la entrada correspondiente a los cambios en las necesidades y expectativas de las partes interesadas (9.3.2 c). |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 §2 registra las no conformidades, causas y acciones, pero omite la verificación de eficacia de las acciones correctivas cerradas. |
| S-14 | 7.4 | N (o O) | Conforme | no | no | — | SIM-PIMS-17 §2-4 determina detalladamente qué, cuándo, a quién y cómo se comunica interna y externamente. |
| S-15 | A.1.2.5 | N (o O) | N | sí | sí | — | SIM-PIMS-24 §3 define el aviso y consentimiento; no obstante, RG-01 evidencia que existen registros de consentimiento sin la evidencia física o digital requerid |
| S-16 | A.1.2.6 | N | N | sí | sí | — | SIM-PIMS-04 §2 y SIM-PIMS-30 §6 establecen la obligatoriedad de evaluar el impacto; sin embargo, RG-03 muestra que el activo ACT-SRV-003 de telepsicología no cu |
| S-17 | 9.1 | N (o O) | O | sí | no | Revisar: Conforme apoyado en citas débiles (E3) | SIM-PIMS-06, SIM-PIMS-32 y SIM-PIMS-13 determinan qué, cómo y cuándo se mide, conservan la información documentada y evalúan el desempeño y la eficacia. |

**Solo con la primera pasada del modelo:** 8 de 17 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | Conforme | 2.ª pasada |
| S-02 | 5.2 | O | N | 1.ª pasada + ajuste del verificador: E5 sin cita verificable → «Falta» |
| S-03 | 5.3 | Conforme | Conforme | 2.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | O | 2.ª pasada + ajuste del verificador: E1, E7 con cita débil → como máximo O |
| S-06 | 7.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E2 sin cita verificable → «Falta»; E5 con cita débil → como máximo O |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | N | N | 2.ª pasada |
| S-09 | A.1.3.9 | N | N | 1.ª pasada |
| S-10 | A.3.11 | Conforme | O | 2.ª pasada + ajuste del verificador: E1 con cita débil → como máximo O |
| S-11 | 9.2.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E2, E3 sin cita verificable → «Falta»; E6 con cita débil → como máximo O |
| S-12 | 9.3.2 | N | N | 1.ª pasada |
| S-13 | 10.2 | O | N | 2.ª pasada |
| S-14 | 7.4 | Conforme | Conforme | 2.ª pasada |
| S-15 | A.1.2.5 | N | N | 1.ª pasada |
| S-16 | A.1.2.6 | N | N | 1.ª pasada |
| S-17 | 9.1 | Conforme | O | 2.ª pasada + ajuste del verificador: E3 con cita débil → como máximo O |

**Detectados:** 13 de 17 · **Clasificación exacta:** 12 de 17 · **No detectados pero con alerta para el revisor:** 1 de 4

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (N): SIM-PIMS-01 §6 define los límites, la aplicabilidad considerando el contexto y los requisitos de partes interesadas, y el tratamiento de datos personales, disponible como información documentada.
- **7.1** (N): SIM-PIMS-01 §3 y SIM-PIMS-02 §4 determinan los recursos presupuestales y la alta dirección se compromete a proporcionarlos.
- **7.5.3** (N): SIM-PIMS-08 §4 detalla los controles de disponibilidad, protección, almacenamiento, control de cambios y disposición, aunque se apoya en un procedimiento en estado borrador (ver [RG-09]).
- **8.1** (N): SIM-PIMS-01, SIM-PIMS-05 y SIM-PIMS-30 planifican e implementan procesos y controles, pero el plan de tratamiento de riesgos y SoA (SIM-PIMS-05) se encuentra presentado al CPSI y pendiente de aprobaci
- **8.2** (O): SIM-PIMS-04 §2, §4 y SIM-PIMS-29 §1 establecen las evaluaciones a intervalos planificados y ante cambios, aplicando los criterios y conservando los resultados.
- **8.3** (N): SIM-PIMS-05 y SIM-PIMS-29 detallan el avance y los controles implementados, pero el plan de tratamiento global se encuentra presentado al CPSI y pendiente de aprobación formal.
- **9.2.1** (O): SIM-PIMS-12 §1-2 establece la realización de auditorías internas anuales que verifican requisitos de la norma, propios de la organización y su implementación eficaz.
- **9.3.1** (O): SIM-PIMS-13 §2 fija los intervalos y §5 evalúa la conveniencia, adecuación y eficacia.
- **A.1.3.2** (O): SIM-PIMS-33 documenta las obligaciones y SIM-PIMS-10 define los medios y el punto de contacto.
- **A.1.3.3** (N): SIM-PIMS-24 §1 y §2 determinan y documentan el contenido de la información y el momento de entrega.
- **A.1.3.4** (N): SIM-PIMS-24 identifica al responsable, describe el tratamiento y asegura su accesibilidad en el portal.
- **A.1.3.5** (O): RG-02 evidencia un mecanismo de retiro operativo, pero SIM-PIMS-10 no regula explícitamente el mecanismo para modificar el consentimiento.
- **A.1.3.6** (O): SIM-PIMS-10 declara la posibilidad de oposición y detalla el mecanismo para ejercerla.
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece la medida de calidad de los datos, pero SIM-PIMS-09 no documenta un aseguramiento formal durante todo el ciclo de vida (O).
- **A.1.4.6** (O): SIM-PIMS-26 §2 establece métodos de eliminación, pero el documento no describe un procedimiento documentado general previo a la tabla.
- **A.1.4.9** (O): SIM-PIMS-26 §2 detalla los métodos de eliminación por activo, pero carece de una política o procedimiento documentado general que regule formalmente el proceso de eliminación.
- **A.2.4.2** (O): SIM-PIMS-26 §4 define el plazo y la purga técnica pero carece de un procedimiento documentado específico de eliminación de archivos temporales.
- **A.2.4.3** (O): SIM-PIMS-23 §4 contempla la devolución y borrado en los convenios, pero no acredita que dicha política se ponga a disposición de los clientes.
- **A.3.4** (O): SIM-PIMS-03 §1 define los roles y responsabilidades y §2 los asigna formalmente con aprobación de la alta dirección.
- **A.3.5** (O): SIM-PIMS-05 §5 menciona la declaración de aplicabilidad de los controles del Anexo A, pero el esquema detallado de clasificación de información no se detalla en los documentos revisados.
- **A.3.7** (O): SIM-PIMS-01 §4 menciona las transferencias y roles, pero no se detallan reglas o procedimientos completos para todo tipo de transferencia interna y externa.
- **A.3.10** (N): SIM-PIMS-05 §3 y los registros de encargados reflejan acuerdos de seguridad con proveedores, aunque existen contratos pendientes de formalización (ej. ENC-02).
- **A.3.13** (N): SIM-PIMS-33 documenta el listado de requisitos legales, regulatorios y contractuales, su enfoque de cumplimiento y el mantenimiento de su actualización.
- **A.3.17** (O): SIM-PIMS-07 detalla las acciones de concienciación, formación continua y los perfiles de competencia requeridos.
- **A.3.18** (O): SIM-PIMS-05 menciona controles generales aplicados, pero no detalla un procedimiento formal o registro específico de identificación, revisión y firma de acuerdos de confidencialidad.
- **A.3.19** (O): Los documentos evaluados no especifican políticas o reglas explícitas de escritorio y pantalla limpios para las unidades de la Universidad.
- **A.3.20** (O): SIM-PIMS-26 aborda plazos de conservación, mas no se detalla la gestión completa del ciclo de vida físico o lógico de los medios de almacenamiento vinculada a una clasificación.
- **A.3.21** (O): SIM-PIMS-26 indica métodos generales de eliminación, pero no especifica un protocolo de verificación formal para el borrado seguro de equipos previos a su baja o reutilización.
- **A.3.22** (O): SIM-PIMS-05 menciona lineamientos de seguridad generales, sin profundizar en medidas criptográficas o de protección específicas aplicadas a los dispositivos de usuario final.
- **A.3.24** (N): SIM-PIMS-29 §3 menciona el respaldo diario como control existente, pero SIM-PIMS-05 §5 no evidencia las pruebas regulares de las copias de seguridad.
- **A.3.25** (O): SIM-PIMS-05 §4 y SIM-PIMS-11 §6 abordan la generación, el guardado y la protección de registros de actividad, pero SIM-PIMS-11 §4 no detalla la etapa de análisis de fallos y excepciones.
- **A.3.26** (O): SIM-PIMS-14 §2 evidencia reglas de envío seguro y cifrado, así como la implementación de medidas, pero SIM-PIMS-05 §5 no detalla la gestión de claves criptográficas.
- **A.3.27** (O): SIM-PIMS-05 §4 menciona de forma general el programa de seguridad de la OTI, pero no establece ni aplica reglas específicas de desarrollo seguro de software.
- **A.3.28** (O): SIM-PIMS-05 §5 no describe la identificación, especificación ni la aprobación formal de requisitos de seguridad para aplicaciones.
- **A.3.29** (O): SIM-PIMS-05 §5 no documenta los principios de ingeniería de sistemas seguros ni su mantenimiento y aplicación.
- **A.3.30** (O): SIM-PIMS-05 §5 aborda acuerdos con proveedores en la nube y de servicios generales, pero no detalla la dirección, supervisión y revisión específica del desarrollo tercerizado.
- **A.3.31** (O): SIM-PIMS-05 §5 y los demás documentos evaluados no describen los criterios para seleccionar, proteger y gestionar la información de prueba.

## 3. Distribución de resultados

Conforme: 33, N: 24, M: 1, O: 33, SIM-PIMS-30 §1 y §6 detallan la planificación de los cambios al PIMS, evaluando su propósito, consecuencias y condiciones previas.: 1, —: 1, Sin evidencia: 15
