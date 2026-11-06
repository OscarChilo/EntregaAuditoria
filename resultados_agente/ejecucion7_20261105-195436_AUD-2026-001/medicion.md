# Medición contra la clave de los archivos sintéticos

Ejecución: `ejecucion7_20261105-195436_AUD-2026-001`

> Sesgo declarado: la misma IA redactó los documentos, la clave y las skills. Medición por requisito.

## 1. Vacíos sembrados

| Clave | Requisito | Esperado | Resultado del agente | Detectado | Clasificación exacta | Alerta del verificador | Evidencia encontrada (agente) |
|---|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | Conforme | no | no | — | SIM-PIMS-01 §2, §3 y §4 determinan las cuestiones externas e internas, excluyen explícitamente el cambio climático por no considerarlo relevante, y establecen l |
| S-02 | 5.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E4) | SIM-PIMS-02 establece la política de privacidad con todos los contenidos requeridos y detalla sus canales de difusión. |
| S-03 | 5.3 | N (o O) | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3) | SIM-PIMS-03 asigna formalmente las responsabilidades del PIMS, incluyendo las dos funciones específicas exigidas. |
| S-04 | 6.1.3 | N | N | sí | sí | — | SIM-PIMS-05 documenta las opciones de tratamiento, controles, programa de seguridad con los 15 temas requeridos, comparación con el Anexo A, SoA, plan formulado |
| S-05 | 6.2 | O (o N) | N | sí | no | Revisar: Conforme apoyado en cita no literal (E7) | SIM-PIMS-06 establece los objetivos de privacidad, su plan de cumplimiento, seguimiento y conservación documentada. |
| S-06 | 7.2 | N | O | no | no | — | SIM-PIMS-07 establece la competencia requerida y los registros, pero SIM-PIMS-07 §3 contradice la evaluación de la eficacia de las acciones de formación. |
| S-07 | 7.5.2 | N | Conforme | no | no | — | SIM-PIMS-08 §3 describe los controles para la identificación, formato, revisión y aprobación de la información documentada. |
| S-08 | A.1.4.8 | N (o O) | O | sí | no | — | SIM-PIMS-09 §2 define plazos específicos de conservación para cada tratamiento, pero SIM-PIMS-05 §3 no detalla formalmente los criterios generales de conservaci |
| S-09 | A.1.3.9 | N (o O) | Sin evidencia | no | no | — | SIM-PIMS-10 §5 detalla el derecho de acceso informando qué datos se tratan, pero omite la entrega explícita de una copia de los datos al titular. |
| S-10 | A.3.11 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E2) | — |
| S-11 | 9.2.2 | N | N | sí | sí | Revisar: Conforme apoyado en cita no literal (E3, E6) | SIM-PIMS-12 establece el programa de auditoría interna con todos los contenidos requeridos y su debida información documentada. |
| S-12 | 9.3.2 | N (o O) | O | sí | no | — | SIM-PIMS-13 §3 incluye la mayoría de las entradas de la revisión por la dirección, pero no contempla los cambios en las necesidades de las partes interesadas (E |
| S-13 | 10.2 | N | O | no | no | — | SIM-PIMS-14 §2 registra la reacción, análisis de causas, acciones y cambios en el PIMS ante no conformidades, pero la columna de verificación de eficacia está e |

**Solo con la primera pasada del modelo:** 3 de 13 detectados. La diferencia se debe a la segunda pasada y al ajuste del verificador (columna «Origen del resultado»).

| Clave | Requisito | 1.ª pasada | Resultado final | Origen |
|---|---|---|---|---|
| S-01 | 4.1 | Conforme | Conforme | 1.ª pasada |
| S-02 | 5.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E4 sin cita verificable en el documento → se tratan como «Falta» |
| S-03 | 5.3 | Conforme | N | 2.ª pasada + ajuste del verificador: E3 sin cita verificable en el documento → se tratan como «Falta» |
| S-04 | 6.1.3 | N | N | 1.ª pasada |
| S-05 | 6.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E7 sin cita verificable en el documento → se tratan como «Falta» |
| S-06 | 7.2 | O | O | 1.ª pasada |
| S-07 | 7.5.2 | Conforme | Conforme | 1.ª pasada |
| S-08 | A.1.4.8 | Conforme | O | 2.ª pasada |
| S-09 | A.1.3.9 | N | Sin evidencia | 1.ª pasada + regla de ausencia total: ningún documento aporta evidencia y la norma no exige información documentada → «Sin evidencia» (se pide evidencia) |
| S-10 | A.3.11 | Conforme | N | 2.ª pasada + ajuste del verificador: E2 sin cita verificable en el documento → se tratan como «Falta» |
| S-11 | 9.2.2 | Conforme | N | 2.ª pasada + ajuste del verificador: E3, E6 sin cita verificable en el documento → se tratan como «Falta» |
| S-12 | 9.3.2 | O | O | 1.ª pasada |
| S-13 | 10.2 | O | O | 1.ª pasada |

**Detectados:** 8 de 13 · **Clasificación exacta:** 5 de 13 · **No detectados pero con alerta para el revisor:** 0 de 5

## 2. Posibles falsos positivos (N u O fuera de los vacíos sembrados y aceptables)

Hay que revisarlos a mano: algunos pueden ser hallazgos reales que la clave no previó.

- **4.3** (N): SIM-PIMS-01 §6 define el alcance del PIMS, los procesos incluidos y su relación con las cuestiones y requisitos previos.
- **5.1** (N): SIM-PIMS-02 y SIM-PIMS-13 demuestran los compromisos de la alta dirección, asignación de recursos y difusión de la política.
- **6.1.1** (O): SIM-PIMS-01 §6 y SIM-PIMS-05 §2 indican que se determinaron los riesgos y se planificaron acciones considerando el contexto y partes interesadas; no se evidencia cómo se evalúa la eficacia de dichas a
- **6.1.2** (N): SIM-PIMS-04 define detalladamente el proceso de evaluación de riesgos de privacidad y la conservación de sus registros.
- **6.3** (N): SIM-PIMS-08 establece el procedimiento para realizar cambios de forma planificada en el PIMS.
- **8.1** (N): SIM-PIMS-03, SIM-PIMS-01 y SIM-PIMS-09 establecen los criterios, control y registro de los procesos del PIMS.
- **8.3** (O): SIM-PIMS-05 muestra avances en las acciones de tratamiento, pero se encuentra pendiente de aprobación formal por el CPSI y firma de los dueños de riesgo.
- **9.1** (N): SIM-PIMS-06 define qué se mide, métodos, periodicidad y evaluación del desempeño del PIMS con respaldo documentado.
- **A.1.2.7** (N): SIM-PIMS-05 §3 identifica un proveedor sin contrato de encargo y declara su estado como parcial (riesgo R-03 pendiente).
- **A.1.4.2** (O): SIM-PIMS-02 §3 establece la proporcionalidad en la recolección de datos, pero SIM-PIMS-05 §3 menciona el control de limitación sin documentar los objetivos o mecanismos específicos de limitación.
- **A.1.4.3** (O): SIM-PIMS-02 §3 declara la legalidad y finalidad del tratamiento, pero SIM-PIMS-05 §3 omite la documentación de los mecanismos específicos de limitación del tratamiento.
- **A.1.4.4** (O): SIM-PIMS-02 §3 establece la medida de calidad, pero SIM-PIMS-09 §2 no documenta el aseguramiento durante todo el ciclo de vida de los datos (la conservación en RAT-06 está en blanco).
- **A.1.4.6** (O): SIM-PIMS-05 §3 menciona la eliminación al final del tratamiento, pero SIM-PIMS-09 §2 deja el plazo de conservación de la bolsa de trabajo en blanco sin un procedimiento documentado.
- **A.1.4.9** (O): SIM-PIMS-05 §3 menciona el control de eliminación A.1.4.9, pero SIM-PIMS-08 §2 no lista un procedimiento específico de eliminación de datos (solo menciona la eliminación de documentos obsoletos a los 
- **A.2.2.2** (O): SIM-PIMS-09 §2 menciona que el tratamiento se realiza según las instrucciones del responsable, pero no detalla cómo el contrato define la asistencia al cliente en sus obligaciones.
- **A.3.8** (O): SIM-PIMS-05 menciona la gestión de identidades como control de mitigación en el tratamiento del riesgo R-01, pero no detalla un procedimiento operativo completo para el ciclo de vida de las identidade
- **A.3.10** (O): SIM-PIMS-02 §7 indica que la política se entrega a los proveedores junto con su contrato, pero SIM-PIMS-05 §3 no documenta de manera completa los requisitos de seguridad específicos acordados con cada
- **A.3.13** (O): SIM-PIMS-01 y SIM-PIMS-02 identifican los requisitos legales y contractuales, pero SIM-PIMS-08 §4 solo indica que las normas externas se registran en la lista maestra con fecha de consulta, sin mostra
- **A.3.14** (O): SIM-PIMS-05 menciona la protección de registros y SIM-PIMS-14 expone el caso de fichas socioeconómicas no resguardadas adecuadamente, evidenciando una protección parcial.
- **A.3.24** (O): SIM-PIMS-08 §4 establece la realización de copias de seguridad diarias en el servidor de la OUIS, pero no aporta evidencia sobre pruebas regulares de dichas restauraciones.
- **A.3.25** (O): SIM-PIMS-08 §4 y §5 documentan la generación y protección de registros de actividad en la plataforma PIMS, pero no especifican su análisis sistemático.
- **A.3.26** (O): SIM-PIMS-05 §3 menciona el control de criptografía como medida de mitigación del riesgo R-05, sin detallar las reglas de uso ni la gestión de claves.

## 3. Distribución de resultados

Conforme: 33, N: 14, O: 19, Sin evidencia: 39, M: 1, Consejo Universitario — Acuerdo simulado N.° 112-2026-CU" [SIM-PIMS-02 Encabezado] · E3 Respalda ← "Se publica en el portal de transparencia y en la intranet institucional. Se comunica a todo el personal por correo institucional y en la inducción de nuevos trabajadores." [SIM-PIMS-02 §7] · E4 Respalda ← "La OPDP revisa esta política cada dos años o cuando haya cambios legales u organizacionales relevantes" [SIM-PIMS-02 §8]: 1
