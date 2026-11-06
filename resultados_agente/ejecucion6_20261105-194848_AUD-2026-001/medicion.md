# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion6_20261105-194848_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-01 §2, §3 y §4 detallan las cuestiones externas e internas, el rol de la organización y la gestión separada de ambos roles. |
| S-02 | 5.2 | N | Conforme | no | no | — | SIM-PIMS-02 establece la política de privacidad con los contenidos requeridos, disponible como información documentada, comunicada y difundida. |
| S-03 | 5.3 | N (o O) | Conforme | no | no | — | SIM-PIMS-03 §2 y §3 asignan y comunican las responsabilidades y autoridades, incluyendo específicamente al responsable de asegurar el cumplimiento de la norma y |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 detalla el proceso de tratamiento de riesgos, opciones, controles, programa de seguridad, comparación con Anexo A, SoA, plan y consideración del Ane |
| S-05 | 6.2 | O (o N) | Conforme | no | no | — | SIM-PIMS-06 establece y planifica los objetivos de privacidad del 2026 cumpliendo todos los elementos exigidos. |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 §2-§3 y §6 determina perfiles, acciones y registros de competencia, pero §3 contradice la evaluación de la eficacia al basarla exclusivamente en la  |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 establece los mecanismos de identificación, formato, revisión y aprobación de la información documentada. |
| S-08 | A.1.4.8 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E1, E2) | SIM-PIMS-05 y SIM-PIMS-09 establecen los plazos de conservación y su limitación a lo necesario para la finalidad. |
| S-09 | A.1.3.9 | N (o O) | Conforme | no | no | — | SIM-PIMS-10 §2 y §5 establecen los medios de solicitud y la entrega de información derivada del derecho de acceso a los datos tratados. |
| S-10 | A.3.11 | N | Conforme | no | no | — | SIM-PIMS-11 define, establece y comunica el proceso, roles y responsabilidades de gestión de incidentes. |
| S-11 | 9.2.2 | N | N | sí | sí | — | SIM-PIMS-12 establece el programa de auditoría, pero no presenta evidencias documentadas de la implementación de dicho programa ni de los resultados, siendo exi |
| S-12 | 9.3.2 | N (o O) | Conforme | no | no | — | SIM-PIMS-13 §3 detalla todas las entradas mínimas requeridas para la revisión por la dirección. |
| S-13 | 10.2 | N | O | no | no | — | SIM-PIMS-14 documenta el registro de no conformidades, correcciones, análisis de causas y acciones correctivas, pero en la columna de verificación de eficacia d |

**Solo con la primera pasada del modelo:** 3 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | Conforme | 1.ª pasada |
| S-02 | 5.2 | Conforme | Conforme | 1.ª pasada |
| S-03 | 5.3 | Conforme | Conforme | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | Conforme | 2.ª pasada |
| S-06 | 7.2 | N | N | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | N | 2.ª pasada + ajuste del verificador: E1, E2 sin cita verificable en el documento → se tratan como «Falta» |
| S-09 | A.1.3.9 | Conforme | Conforme | 1.ª pasada |
| S-10 | A.3.11 | Conforme | Conforme | 1.ª pasada |
| S-11 | 9.2.2 | N | N | 1.ª pasada |
| S-12 | 9.3.2 | Conforme | Conforme | 1.ª pasada |
| S-13 | 10.2 | O | O | 1.ª pasada |

**Detectados:** 4 de 13 · **Clasificación exacta:** 4 de 13 · **No detectados pero con alerta para el revisor:** 0 de 9

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **6.1.1** (N): SIM-PIMS-01 §6 determina riesgos y oportunidades a partir del contexto y partes interesadas, y SIM-PIMS-05 §3 planifica acciones para abordarlos; sin embargo, no detalla cómo se integran en los proces
- **8.1** (N): SIM-PIMS-01, SIM-PIMS-03, SIM-PIMS-04, SIM-PIMS-06 y SIM-PIMS-09 describen la planificación, implementación y control de los procesos del PIMS.
- **A.1.2.7** (N): SIM-PIMS-05 §3 identifica proveedores encargados (R-03), pero la implementación de los contratos y los controles de la Tabla A.2 está pendiente de formalización (estado parcial / en riesgo).
- **A.1.2.8** (O): SIM-PIMS-01 §4 y RAT-07 (SIM-PIMS-09 §2) declaran roles de encargado e instituciones en convenio, pero no detallan formalmente la determinación de roles y responsabilidades de corresponsabilidad con d
- **A.1.3.2** (O): SIM-PIMS-01 §2 y SIM-PIMS-10 §2 documentan obligaciones y canales para atenderlas, pero no se evidencia de forma explícita el punto de contacto actualizado por un medio similar al de recolección.
- **A.1.4.2** (O): SIM-PIMS-02 §3 establece el principio de proporcionalidad, pero el documento de alcance SIM-PIMS-01 §6 no documenta los objetivos o mecanismos específicos de limitación de recolección para cada proces
- **A.1.4.3** (O): SIM-PIMS-09 detalla los datos tratados por actividad, pero faltan documentos que describan los mecanismos de limitación del tratamiento.
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece el principio de calidad de los datos, pero no se encuentra un aseguramiento documentado específico durante todo el ciclo de vida.
- **A.1.4.6** (O): SIM-PIMS-05 §3 contempla la eliminación al final del tratamiento, pero no se detalla un procedimiento específico documentado para la eliminación o anonimización temprana.
- **A.1.4.9** (O): SIM-PIMS-14 §2 menciona la eliminación con acta, pero no se evidencia una política o procedimiento documentado general de eliminación de datos.
- **A.1.4.10** (O): SIM-PIMS-05 §3 incluye el control de transmisión y SIM-PIMS-14 §2 menciona medidas de cifrado, pero no se encuentran documentados formalmente los controles específicos que aseguran que los datos llega
- **A.2.2.3** (O): SIM-PIMS-09 §2 menciona la finalidad según instrucciones pero no aporta evidencia de las instrucciones documentadas del cliente.
- **A.2.4.4** (O): SIM-PIMS-05 §3 menciona el tratamiento del riesgo pero no detalla controles concretos sobre la transmisión por redes para este rol.
- **A.3.7** (O): SIM-PIMS-05 menciona transferencias y envíos, pero no se halló un procedimiento o regla formal y general de transferencia interna y externa.
- **A.3.9** (O): SIM-PIMS-03 menciona el bloqueo de accesos por el jefe de la OUIS, pero no detalla un procedimiento completo de otorgamiento, revisión y modificación de accesos.
- **A.3.10** (O): SIM-PIMS-02 menciona la entrega a proveedores que tratan datos por encargo, pero no detalla el acuerdo específico de los requisitos de seguridad según el tipo de relación para todos los proveedores.
- **A.3.13** (O): SIM-PIMS-01 identifica requisitos legales y normativos, pero no se evidencia un registro dedicado de actualización continua de requisitos legales y contractuales de seguridad.
- **A.3.23** (O): SIM-PIMS-05 §3 menciona la autenticación de doble factor para el riesgo R-01, pero ningún documento detalla procedimientos generales de autenticación segura vinculados a las restricciones de acceso.
- **A.3.24** (O): SIM-PIMS-08 §4 indica que se realiza una copia de seguridad diaria en el servidor de la OUIS, pero no aporta evidencia sobre pruebas regulares de dichas copias.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 indican que los accesos y registros quedan en la bitácora de seguridad y se protegen contra modificaciones, pero no se evidencia un proceso formal para su análisis sistemático.
- **A.3.26** (O): SIM-PIMS-05 §3 y SIM-PIMS-14 §2 mencionan la criptografía y el uso de carpetas cifradas para el riesgo R-05, pero no detallan las reglas de uso formalmente definidas ni los procedimientos de gestión d

## 3. Distribución de resultados

Conforme: 43, M: 1, N: 7, Sin evidencia: 37, O: 19, Consejo Universitario — Acuerdo simulado N.° 112-2026-CU" [SIM-PIMS-02 § Tabla] · E3 Respalda ← "Se publica en el portal de transparencia y en la intranet institucional. Se comunica a todo el personal por correo institucional y en la inducción de nuevos trabajadores." [SIM-PIMS-02 §7] · E4 Respalda ← "La OPDP revisa esta política cada dos años o cuando haya cambios legales u organizacionales relevantes" [SIM-PIMS-02 §8]: 1
