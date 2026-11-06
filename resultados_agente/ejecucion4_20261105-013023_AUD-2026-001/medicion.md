# Medición contra la clave de la simulación

Ejecución: `ejecucion4_20261105-013023_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | O | sí | no | — | SIM-PIMS-01 §2 y §3 detallan las cuestiones externas e internas, y §4 define el rol de responsable y de encargado por separado. El elemento E2 (cambio climático |
| S-02 | 5.2 | N | Conforme | no | no | — | SIM-PIMS-02 establece y difunde la política de privacidad de la Universidad cubriendo todos sus contenidos requeridos. |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 asigna y comunica las responsabilidades del PIMS, incluyendo las dos funciones específicas. |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 define y aplica el proceso de tratamiento y SoA, pero el plan se encuentra pendiente de aprobación y firma por los dueños del riesgo (SIM-PIMS-05 §1 |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E2, E4, E8) | SIM-PIMS-06 establece los objetivos de privacidad, sus indicadores, metas, plan y seguimiento. |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 determina las competencias, define perfiles, acciones de capacitación y conserva registros, pero contradice la evaluación de la eficacia al consider |
| S-07 | 7.5.2 | N | N | sí | sí | — | SIM-PIMS-08 define los criterios de identificación, formato y aprobación, pero el propio procedimiento se encuentra en estado borrador sin firmar ni aprobar for |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E2) | SIM-PIMS-09 §2 especifica los plazos de conservación para cada actividad y el requisito define la limitación de la conservación. |
| S-09 | A.1.3.9 | N (o O) | Conforme | no | no | — | SIM-PIMS-10 §2 y §5 establecen el canal y la entrega de información derivada del derecho de acceso en el marco de las solicitudes ARCO-P. |
| S-10 | A.3.11 | N | Conforme | no | no | — | SIM-PIMS-11 define, establece y comunica el proceso, roles y responsabilidades para la gestión de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E3, E4) | SIM-PIMS-12 establece y mantiene un programa de auditoría interna que cubre frecuencia, métodos, responsabilidades, criterios y presentación de resultados. |
| S-12 | 9.3.2 | N (o O) | O | sí | no | — | SIM-PIMS-13 §3 incluye la mayoría de las entradas requeridas para la revisión por la dirección, pero omite explícitamente los cambios en las necesidades de las  |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 documenta la gestión de no conformidades, correcciones, análisis de causas y acciones correctivas, pero en las columnas de verificación de eficacia  |

**Solo con la primera pasada del modelo:** 6 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | O | 1.ª pasada |
| S-02 | 5.2 | Conforme | Conforme | 2.ª pasada |
| S-03 | 5.3 | Conforme | Conforme | 2.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E2, E4, E8 sin cita verificable en el documento → se tratan como «Falta» |
| S-06 | 7.2 | N | N | 1.ª pasada |
| S-07 | 7.5.2 | N | N | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E2 sin cita verificable en el documento → se tratan como «Falta» |
| S-09 | A.1.3.9 | Conforme | Conforme | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 1.ª pasada |
| S-11 | 9.2.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E3, E4 sin cita verificable en el documento → se tratan como «Falta» |
| S-12 | 9.3.2 | O | O | 1.ª pasada |
| S-13 | 10.2 | N | N | 1.ª pasada |

**Detectados:** 9 de 13 · **Clasificación exacta:** 6 de 13 · **No detectados pero con alerta para el revisor:** 0 de 4

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **6.1.1** (N): SIM-PIMS-01 y SIM-PIMS-05 determinan riesgos y oportunidades a partir del contexto y planifican acciones para abordarlos.
- **6.1.2** (N): SIM-PIMS-04 define detalladamente el proceso de evaluación de riesgos de privacidad, sus criterios, análisis y conservación.
- **6.3** (O): SIM-PIMS-01 menciona que la Universidad implementa y mantiene el PIMS y describe su mapa de procesos, pero no detalla un procedimiento específico para la planificación y control de los cambios al PIMS
- **7.5.3** (N): SIM-PIMS-08 establece las disposiciones para el control, disponibilidad, protección y conservación de la información documentada.
- **8.1** (O): SIM-PIMS-01, SIM-PIMS-03 y SIM-PIMS-13 planifican e implementan procesos y controles externos, pero no se evidencia el control formal de cambios planificados ni la revisión de cambios no previstos (E4
- **8.2** (N): SIM-PIMS-04 establece la realización de evaluaciones de riesgos a intervalos planificados y ante cambios significativos, aplicando los criterios definidos y conservando resultados.
- **8.3** (N): SIM-PIMS-05 detalla el plan de tratamiento, pero este se encuentra pendiente de aprobación por el CPSI y con acciones en curso (E1), lo que demuestra que no está plenamente implementado.
- **9.1** (N): SIM-PIMS-06 determina qué, cómo y cuándo se mide, analizando el desempeño y la eficacia del PIMS.
- **A.1.2.2** (N): SIM-PIMS-02 e Identificación en SIM-PIMS-09 establecen y documentan las finalidades específicas y delimitadas del tratamiento.
- **A.1.2.3** (N): SIM-PIMS-09 determina y documenta la base legal pertinente para cada finalidad y permite demostrar su cumplimiento mediante su conservación.
- **A.1.2.4** (N): SIM-PIMS-10 §1 regula solicitudes ARCO-P pero omite un proceso documentado para demostrar si, cuándo y cómo se obtuvo el consentimiento.
- **A.1.2.5** (N): SIM-PIMS-09 §2 menciona consentimientos para bolsa de trabajo y bienestar pero no hay un proceso documentado de obtención y registro.
- **A.1.2.6** (N): SIM-PIMS-04 establece la evaluación de la necesidad de impacto en la privacidad ante cambios significativos o tratamientos nuevos.
- **A.1.2.7** (O): SIM-PIMS-05 §3 identifica al proveedor de aulas virtuales y la necesidad del contrato, pero este se encuentra pendiente de firma (riesgo R-03).
- **A.1.2.8** (N): SIM-PIMS-01 determina los roles y responsabilidades respectivos en los tratamientos, incluyendo la distinción de roles como encargado.
- **A.1.3.3** (N): SIM-PIMS-01 §5 menciona que se informa a los titulares, pero ningún documento determina ni detalla explícitamente qué información se entrega y en qué momento o frecuencia.
- **A.1.3.5** (N): SIM-PIMS-10 §5 detalla los derechos ARCO-P pero no define un mecanismo específico para modificar o retirar el consentimiento.
- **A.1.4.4** (O): SIM-PIMS-02 menciona el principio de calidad y SIM-PIMS-09 detalla los plazos de conservación, pero falta documentar los mecanismos específicos de aseguramiento durante el ciclo de vida.
- **A.1.4.5** (N): SIM-PIMS-05 menciona controles generales de minimización en la tabla de tratamiento de riesgos (R-06), pero ningún documento define objetivos específicos de minimización ni mecanismos como la desident
- **A.1.4.6** (N): SIM-PIMS-05 incluye el control de eliminación en el plan de tratamiento de riesgos, pero SIM-PIMS-09 no detalla un procedimiento específico para la eliminación o anonimización.
- **A.1.4.9** (N): SIM-PIMS-14 menciona la eliminación de documentos físicos mediante acta, pero SIM-PIMS-08 limita la disposición de documentos obsoletos a un plazo genérico sin detallar procedimientos de eliminación d
- **A.1.5.3** (N): SIM-PIMS-05 indica que se realizan transferencias internacionales y SIM-PIMS-09 señala que hay servidores en el extranjero, pero ninguno especifica ni documenta los países u organismos de destino.
- **A.1.5.4** (N): SIM-PIMS-09 registra destinatarios en las actividades de tratamiento, pero no documenta un registro específico de las transferencias hacia y desde terceros ni mecanismos formales de cooperación para a
- **A.1.5.5** (N): SIM-PIMS-09 menciona destinatarios generales por actividad, pero no registra de forma específica las divulgaciones individuales a terceros detallando qué datos, a quién y cuándo.
- **A.2.2.3** (O): SIM-PIMS-09 §2 indica que el tratamiento se realiza según las instrucciones del responsable, pero no se evidencia el documento con las instrucciones formales del cliente.
- **A.2.2.4** (N): SIM-PIMS-09 describe los tratamientos del Centro de Idiomas como encargado, pero ningún documento establece la prohibición de uso para marketing ni la condición del servicio respecto al consentimiento
- **A.2.2.5** (N): SIM-PIMS-01 y los demás documentos analizados no contienen un mecanismo ni procedimiento para informar al cliente si una instrucción de tratamiento infringe requisitos legales (A.2.2.5 E1).
- **A.2.2.6** (N): SIM-PIMS-01 y SIM-PIMS-09 describen las actividades como encargado del Centro de Idiomas, pero no establecen los mecanismos para entregar información al cliente para demostrar su cumplimiento (A.2.2.6
- **A.2.3.2** (N): Los documentos revisados no describen los medios específicos ofrecidos al cliente (responsable) para atender a los titulares cuando actúa como encargado (A.2.3.2 E1).
- **A.2.4.2** (N): Los documentos describen la eliminación general de documentos y registros (p. ej., SIM-PIMS-08 §4), pero no regulan específicamente el procedimiento ni el plazo para archivos temporales del rol de enc
- **A.2.4.3** (N): Ningún documento detalla la capacidad técnica u organizativa para devolver, transferir o eliminar de forma segura los datos del cliente, ni la disponibilidad de dicha política.
- **A.2.5.2** (N): SIM-PIMS-09 menciona transferencias para el rol de responsable (RAT-05), pero no regula el aviso al cliente sobre la base de transferencias internacionales, cambios ni el derecho de oposición o termin
- **A.2.5.4** (N): SIM-PIMS-09 incluye destinatarios generales pero no un registro detallado de divulgaciones a terceros (qué datos, a quién y cuándo) aplicable a los tratamientos como encargado.
- **A.2.5.5** (N): Ninguno de los documentos entregados contiene procedimientos o referencias a la notificación de solicitudes de divulgación jurídicamente vinculantes al cliente (A.2.5.5 E1).
- **A.2.5.6** (N): Ningún documento establece directrices para rechazar solicitudes no vinculantes, consultar al cliente o limitar la divulgación a las autorizaciones contractuales.
- **A.2.5.7** (N): Los documentos describen proveedores y contratos, pero no establecen un mecanismo para informar al cliente sobre el uso de subcontratistas antes de contratarlos (A.2.5.7 E1).
- **A.2.5.8** (N): La documentación del PIMS no incluye directrices específicas sobre la contratación de subcontratistas conforme a los términos del contrato con el cliente (A.2.5.8 E1).
- **A.2.5.9** (N): No se evidencia ningún procedimiento para notificar altas o reemplazos de subcontratistas bajo autorización general ni para gestionar la oposición del cliente.
- **A.3.7** (O): SIM-PIMS-05 y SIM-PIMS-14 abordan casos de envío de datos y publicación, pero falta un procedimiento o reglas integrales que cubran todos los medios de transferencia interna y externa.
- **A.3.9** (N): SIM-PIMS-03 §2 detalla las responsabilidades de gestión de accesos y el requisito establece la política aplicable.
- **A.3.16** (O): SIM-PIMS-09 contempla la revisión anual del registro de tratamientos, pero no presenta una revisión regular y general del cumplimiento de todas las políticas y normas de seguridad.
- **A.3.17** (N): SIM-PIMS-07 detalla los perfiles de competencia, el programa de capacitación y las actualizaciones periódicas aplicadas según el rol.
- **A.3.18** (N): SIM-PIMS-05 §3 menciona los controles del Anexo A, pero no identifica, documenta, revisa ni demuestra la firma de acuerdos de confidencialidad con el personal y terceros.
- **A.3.19** (N): SIM-PIMS-05 §3 lista los riesgos y tratamientos, pero no define ni demuestra la aplicación de reglas de escritorio y pantalla limpios.
- **A.3.20** (N): SIM-PIMS-05 §3 menciona controles generales como A.1.4.9 de eliminación, pero no detalla la gestión completa de los medios de almacenamiento en su ciclo de vida según la clasificación.
- **A.3.21** (N): SIM-PIMS-05 §3 incluye tratamientos de riesgos, pero no contiene evidencia sobre la verificación del borrado seguro de equipos antes de eliminarlos o reutilizarlos.
- **A.3.22** (N): SIM-PIMS-05 §3 enumera tratamientos generales (como cifrado en transmisiones o doble factor), pero no describe ni demuestra medidas específicas de protección en los dispositivos de usuario.
- **A.3.23** (O): SIM-PIMS-05 §3 y SIM-PIMS-14 §2 identifican e implementan la tecnología de doble factor para mitigar el riesgo R-01, pero no detallan un procedimiento vinculado a las restricciones de acceso.
- **A.3.24** (O): SIM-PIMS-08 §4 establece copias de seguridad diarias en el servidor de la OUIS, pero no menciona pruebas periódicas de las mismas.
- **A.3.25** (O): SIM-PIMS-08 §4 e SIM-PIMS-11 registran actividad y protegen la bitácora de seguridad, pero no evidencian un análisis formal y regular de dichos registros.
- **A.3.26** (O): SIM-PIMS-05 §3 y SIM-PIMS-14 §2 mencionan la criptografía y el cifrado de carpetas implementados, pero no detallan reglas completas de uso ni la gestión de claves.
- **A.3.27** (O): SIM-PIMS-05 §4 menciona el programa de seguridad de la OUIS que abarca el desarrollo seguro, pero no detalla la aplicación específica de dichas reglas.
- **A.3.28** (N): SIM-PIMS-05 §4 menciona el programa de seguridad de la OUIS, pero no especifica la identificación, especificación y aprobación de requisitos de seguridad en el desarrollo o adquisición de aplicaciones
- **A.3.29** (N): SIM-PIMS-05 §4 alude al plan de seguridad de TI, pero no establece ni documenta los principios de ingeniería de sistemas seguros.
- **A.3.30** (N): SIM-PIMS-05 §4 menciona el programa de seguridad de la OUIS, mas no detalla la dirección, supervisión y revisión del desarrollo tercerizado.
- **A.3.31** (N): SIM-PIMS-05 §4 menciona el programa de seguridad, pero no aborda la selección, protección ni gestión de la información de prueba.

## 3. Distribución de resultados

O: 14, Conforme: 36, N: 52, Sin evidencia: 4, M: 2
