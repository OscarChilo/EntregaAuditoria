# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion9_20261202-222400_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | O | sí | no | — | SIM-PIMS-01 §2 y §4 identifican las cuestiones externas e internas y los roles de responsable y encargado, pero omiten determinar si el cambio climático es una  |
| S-02 | 5.2 | N | N | sí | sí | — | SIM-PIMS-02 establece una política de privacidad con la mayoría de contenidos mínimos y difusión, pero omite expresamente el compromiso de mejora continua del P |
| S-03 | 5.3 | N (o O) | O | sí | no | — | SIM-PIMS-03 asigna y comunica responsabilidades y autoridades, incluyendo la de asegurar el cumplimiento de la norma, pero la función de informar directamente a |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 detalla las opciones, controles, programa de seguridad, SoA y conservación de registros, pero SIM-PIMS-05 §6 evidencia que el plan se encuentra pend |
| S-05 | 6.2 | O (o N) | Conforme | no | no | — | SIM-PIMS-06 establece los objetivos coherentes con la política, medibles, con consideración de requisitos aplicables, comunicación, revisión, disponibilidad com |
| S-06 | 7.2 | N | N | sí | sí | — | SIM-PIMS-07 establece las competencias y registros de asistencia, pero §3 contradice la evaluación de la eficacia de las acciones de formación. |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 establece las reglas de identificación, formato, revisión y aprobación de la información documentada. |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | — | SIM-PIMS-05 §3 establece el control A.1.4.8 para mitigar el riesgo R-04 por conservación indefinida, y SIM-PIMS-09 §2 detalla los plazos de conservación para la |
| S-09 | A.1.3.9 | N (o O) | Sin evidencia | no | no | — | SIM-PIMS-10 §5 aborda el acceso informando qué datos se tratan, pero no contempla ni documenta la entrega explícita de una copia de los datos al titular ni el p |
| S-10 | A.3.11 | N | O | no | no | — | SIM-PIMS-11 define el propósito y el procedimiento de gestión de incidentes y SIM-PIMS-03 asigna los roles generales, pero el documento no detalla la comunicaci |
| S-11 | 9.2.2 | N | Conforme | no | no | — | SIM-PIMS-12 detalla el programa y plan de auditoría con frecuencia, métodos, responsabilidades, consideración de resultados previos, objetivos, criterios, alcan |
| S-12 | 9.3.2 | N (o O) | O | sí | no | — | SIM-PIMS-13 §3 incluye los temas de revisión de la dirección, pero omite expresamente el elemento E3 (cambios en necesidades y expectativas de las partes intere |
| S-13 | 10.2 | N | N | sí | sí | — | SIM-PIMS-14 registra la reacción, análisis de causas, evaluación de repetición, acciones correctivas, cambios y la información documentada, pero deja vacía la c |

**Solo con la primera pasada del modelo:** 9 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | O | O | 1.ª pasada |
| S-02 | 5.2 | N | N | 1.ª pasada |
| S-03 | 5.3 | O | O | 1.ª pasada |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | Conforme | 1.ª pasada |
| S-06 | 7.2 | N | N | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | O | O | 1.ª pasada |
| S-09 | A.1.3.9 | N | Sin evidencia | 1.ª pasada + regla de ausencia total: ningún documento aporta evidencia y la norma no exige información documentada → «Sin evidencia» (se pide evidencia) |
| S-10 | A.3.11 | Conforme | O | 2.ª pasada |
| S-11 | 9.2.2 | Conforme | Conforme | 1.ª pasada |
| S-12 | 9.3.2 | O | O | 1.ª pasada |
| S-13 | 10.2 | N | N | 1.ª pasada |

**Detectados:** 8 de 13 · **Clasificación exacta:** 4 de 13 · **No detectados pero con alerta para el revisor:** 0 de 5

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **5.1** (O): SIM-PIMS-02 y SIM-PIMS-13 demuestran el liderazgo de la alta dirección en cuanto a política, integración, recursos, comunicación, resultados y mejora, pero no se evidencia el apoyo a otros roles de di
- **8.1** (N): SIM-PIMS-01 §7 menciona el mapa de procesos, pero ningún documento define criterios operativos formales, controles detallados de procesos externos ni registros específicos que den confianza de su ejec
- **8.3** (O): SIM-PIMS-05 detalla el plan y su seguimiento en el módulo de Riesgos, pero se encuentra pendiente de aprobación por el CPSI.
- **A.1.2.2** (N): SIM-PIMS-09 §2 identifica y documenta las finalidades específicas de cada tratamiento en el registro.
- **A.1.2.4** (N): SIM-PIMS-10 establece canales y recepción pero carece de un proceso documentado específico para demostrar si, cuándo y cómo se obtuvo el consentimiento (A.1.2.4 E3).
- **A.1.2.7** (N): SIM-PIMS-05 §3 indica el riesgo R-03 sobre el proveedor de la plataforma de aulas virtuales sin contrato de encargo, evidenciando la falta de contratos escritos y de abordaje de controles con encargad
- **A.1.3.4** (O): SIM-PIMS-02 §1 identifica al responsable y SIM-PIMS-01 describe el contexto, pero falta evidencia documental de un mecanismo que asegure información clara y fácilmente accesible directamente para el t
- **A.1.4.2** (O): SIM-PIMS-05 §3 muestra que el riesgo R-06 se abordó limitando la recolección tras publicar resultados con DNI completo; falta documentar de manera formal los objetivos o mecanismos generales de limita
- **A.1.4.3** (O): SIM-PIMS-05 §3 registra la mitigación del riesgo R-06 vinculado al control A.1.4.3; no se detallan en los documentos vigentes los mecanismos documentados específicos que limitan el tratamiento en todo
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece el principio de calidad para mantener datos exactos y actualizados; sin embargo, SIM-PIMS-05 §5 no incluye un aseguramiento documentado específico sobre este mantenimiento a l
- **A.1.4.6** (O): SIM-PIMS-05 §3 contempla la mitigación del riesgo R-04 aplicando A.1.4.6, pero SIM-PIMS-09 §2 muestra celdas de conservación sin plazo definido para RAT-06 (Bolsa de trabajo).
- **A.1.4.9** (O): SIM-PIMS-05 §3 incluye el control A.1.4.9 para la mitigación del riesgo R-02 en Bienestar, sin embargo SIM-PIMS-08 §4 solo regula la eliminación de documentos obsoletos del PIMS y carece de un procedi
- **A.1.4.10** (O): SIM-PIMS-05 §3 registra la selección del control A.1.4.10 (junto con A.3.26 Criptografía) para mitigar el riesgo R-05 en el envío de listas de notas, pero falta documentar formalmente la totalidad de 
- **A.3.3** (N): SIM-PIMS-02 define, aprueba, publica, comunica y establece la revisión periódica de la política de privacidad.
- **A.3.4** (N): SIM-PIMS-03 define los roles y responsabilidades de seguridad y detalla su asignación y comunicación.
- **A.3.7** (O): SIM-PIMS-05 (§3) identifica riesgos y acciones sobre transmisiones (como envíos de notas por correo), pero no se dispone de un conjunto integral de reglas o procedimientos que cubran todos los medios 
- **A.3.9** (O): SIM-PIMS-03 asigna la atribución de bloquear accesos a la OTI, pero no se evidencia una política o conjunto formal de reglas específicas de control de acceso que rija este proceso.
- **A.3.16** (O): SIM-PIMS-05 (§7) prevé seguimientos trimestrales por parte de la OPDP, pero no se detalla un programa o rutina específica centrada en la revisión regular del cumplimiento operativo de todas las políti
- **A.3.23** (O): SIM-PIMS-05 §3 identifica la tecnología de autenticación segura (doble factor), pero no detalla su vinculación con las restricciones de acceso.
- **A.3.24** (O): SIM-PIMS-08 §4 menciona copias de seguridad diarias, pero no documenta pruebas regulares de las mismas.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 indican que se generan y protegen registros mediante la bitácora de seguridad, sin evidenciar su análisis periódico.

## 3. Distribución de resultados

O: 20, Conforme: 39, N: 10, Sin evidencia: 38, M: 1
