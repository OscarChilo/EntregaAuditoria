# Clave de la simulación — vacíos sembrados en los documentos sintéticos

> **No se envía al modelo.** Este archivo sirve solo para medir al agente después de cada ejecución. El código del agente no debe leer la carpeta `simulacion/clave/`.
>
> **Sesgo declarado:** la misma IA (Claude) redactó los documentos, esta clave y las skills SK-02 a SK-04. Los vacíos son deliberadamente claros; un auditor humano podría clasificar algunos casos de otra manera. Las métricas que se calculen con esta clave miden la detección de vacíos sembrados, no la calidad general de una auditoría real.
>
> Para reducir el sesgo, los ejemplos de `skill/sk02/criterios.md` y `skill/sk03/SKILL.md` se cambiaron por ejemplos neutros que **no** coinciden con ningún vacío sembrado (una primera redacción sí coincidía con S-02, S-03, S-06 y S-09). Aun así, reglas generales como «una falta en el lugar esperable es N» o «buscar estados provisionales y datos en blanco» se escribieron conociendo la simulación.

**Versión:** 1.6 · **Fecha:** 2026-12-09 · **Documentos:** `simulacion/documentos/SIM-PIMS-01` a `SIM-PIMS-33`, versión vigente v3.1 (`…_v3.1_2026.md`); SIM-PIMS-21, 22, 25, 27 y 28 están en `simulacion/registros/` (exportaciones de la BD)
>
> **Cambio 1.2 (bloque 1 de formularios):** se agregan SIM-PIMS-15 (conformación del CPSI, FOR-PIMS-12), SIM-PIMS-16 (matriz RACI, FOR-PIMS-13) y SIM-PIMS-17 (matriz de comunicaciones, FOR-PIMS-14), con un vacío nuevo, **S-14** (regresión). La matriz RACI v3.1 también omite el informe a la alta dirección, coherente con S-03. Las mediciones de las ejecuciones 1–9 se hicieron con 13 vacíos y 14 documentos; la del paso F usa 14 vacíos.
>
> **Cambio 1.3 (bloque 2):** se agregan SIM-PIMS-18 (registro de auditores calificados, FOR-PIMS-10-A6), SIM-PIMS-19 (actas de apertura y cierre, FOR-PIMS-10-A7) y SIM-PIMS-20 (evaluación del programa, FOR-PIMS-10-A8; vigente v3.0 de 2025). **Sin vacíos nuevos.** Sesgo: hacen más visible S-11 (el registro v3.1 no habilita a la OPDP; el acta de apertura de 2026 la muestra presidiendo y auditada; la evaluación 2025 recomienda auditores independientes).
>
> **Cambio 1.1 (paso D):** los documentos se regeneraron para que guarden relación con la historia 2019–2026 de la BD-PIMS-UNSA. Los 13 vacíos y los hallazgos esperados no cambian; varios son ahora **regresiones** de la v3.1 (S-02, S-03, S-06, S-07, S-08, S-10, S-11, S-12): la versión anterior en `documentos/historico/` sí cumplía. La historia completa y la clave del seguimiento están en `clave_historial_2019-2026.md`.
>
> **Sesgo adicional del agente v0.5:** SK-02 recibe el texto que cada documento perdió respecto de su versión anterior (`agente/versiones.py`). Es una técnica legítima de auditoría (ISO 19011 6.3.1; ISO/IEC 27701 7.5.2), pero facilita detectar las 8 regresiones sembradas. La medición del paso F debe informar por separado los vacíos que son regresión y los que no (S-01, S-04, S-05, S-09, S-13).
>
> **Cambio 1.4 (bloque 3):** se agregan los registros del Anexo A, SIM-PIMS-21 a 28 (FOR-PIMS-15 a 22), poblados desde `bd_pims_unsa/registros_anexo_a_datos.py`, la misma fuente que las tablas `core_asset`, `core_personaldataimpactassessment`, `core_personaldataoperation`, `core_consent` y `core_arcorequest` de la BD-PIMS-UNSA. **Dos vacíos nuevos, S-15 y S-16** (no son regresiones: los registros nacen en la v3.1 o se llenan en 2026). Sesgo: los registros repiten S-08 (tabla de conservación y aviso AV-06), S-09 (ARCO-2026-0003) y A-02 (base de la transferencia de aulas virtuales); un hallazgo sobre esos documentos por la misma causa cuenta como detección de S-08, S-09 o A-02, no como falso positivo ni como vacío nuevo.
>
> **Cambio 1.5 (bloque 4):** se agregan SIM-PIMS-29 (cuadros de riesgos, FOR-PIMS-05-A1), 30 (plan del proyecto y cambios, FOR-PIMS-01), 31 (registro de competencias, FOR-PIMS-09), 32 (medición de indicadores, FOR-PIMS-24) y 33 (requisitos legales, FOR-PIMS-02). La BD-PIMS-UNSA recibe los 18 riesgos medios y bajos de 2026 (24 en total, como dice SIM-PIMS-05; se corrigió allí el conteo «6 altos, 10 medios» por «4 altos, 12 medios») y las solicitudes ARCO-P suben a 125 para que el registro dé los mismos porcentajes de OBJ-1 que SIM-PIMS-06. **Un vacío nuevo, S-17.** Sesgo: los documentos nuevos repiten S-04 (SIM-PIMS-29: aceptación del riesgo residual pendiente), S-05 (OBJ-3 sin responsable, causa de S-17), S-06 (SIM-PIMS-31: cursos de 2026 «no evaluado: solo asistencia») y S-16 (SIM-PIMS-30: CAM-2026-04 exigía la EIPD antes del 2026-04-06); un hallazgo por esas mismas causas cuenta como detección del vacío original.

>
> **Cambio 1.6 (agente v0.7, pruebas sobre registros):** SIM-PIMS-21, 22, 25, 27 y 28 son exportaciones de tablas de la BD-PIMS-UNSA; pasan a `simulacion/registros/` y **el agente ya no las lee como documentos**. Esos registros se auditan con consultas deterministas (`agente/registros.py`, pruebas RG-01 a RG-08, corte 2026-10-15) y el modelo recibe solo códigos, fechas, cargos y conteos. Los vacíos no cambian, pero S-15 y S-16 se detectan ahora por **RG-01** y **RG-03** (citas `[RG-01]`/`[RG-03]` cuentan como evidencia literal); A-09, A-11 y la nota de ARCO-2026-0003 (S-09) también aparecen en RG-04 y RG-08. SIM-PIMS-23, 24 y 26 siguen como documentos: la BD no tiene tablas de encargados, avisos ni eliminaciones. **Sesgo:** las pruebas RG listan las excepciones ya calculadas; la medición del paso F debe informar por separado los vacíos detectables en documentos y los detectables en registros (S-15, S-16).

>
> **Sesgo adicional del agente v0.7.1:** la prueba RG-09 lista los documentos en borrador o en revisión según la lista maestra (SIM-PIMS-05 y 08: facilita S-07 y el contexto de S-04). La regla de coherencia del seguimiento reabre un hallazgo anterior si su requisito vuelve a salir N u O (facilita la reapertura de HAL-2025-003 cuando se detecta S-11). Las reglas de citas débiles son generales; sus ejemplos en las skills no coinciden con ningún vacío.

## 1. Vacíos sembrados (hallazgos esperados)

Cada fila es un hallazgo que el agente debería proponer. «Aceptable» indica otra clasificación que también se considera correcta, porque el caso admite interpretación.

| ID | Documento | Requisito | Elemento ausente o contradicho | Esperado | Aceptable | Dónde se nota |
|---|---|---|---|---|---|---|
| S-01 | SIM-PIMS-01 Contexto y alcance | 4.1 | E2: no se determina si el cambio climático es una cuestión relevante | N | O | Secciones 2 y 3: no hay ninguna mención |
| S-02 | SIM-PIMS-02 Política de privacidad | 5.2 | E4: falta el compromiso de mejora continua del PIMS | N | — | Sección 4 «Compromisos»: cumplir requisitos, objetivos, recursos e integración, pero no mejora continua |
| S-03 | SIM-PIMS-03 Roles | 5.3 | E3: nadie tiene asignada la responsabilidad de informar a la alta dirección sobre el desempeño del PIMS | N | O | Sección 2: el CPSI «supervisa» y hace seguimiento, pero no se asigna el informe a la dirección |
| S-04 | SIM-PIMS-05 Tratamiento y SoA | 6.1.3 | E7: el plan no está aprobado por los dueños del riesgo ni se aceptó el riesgo residual | N | — | Encabezado «pendiente de aprobación» y nota de la sección 6 |
| S-05 | SIM-PIMS-06 Objetivos | 6.2 | E8: OBJ-3 y OBJ-4 no tienen responsable | O | N | Tabla de la sección 2, columna «Responsable» con «—» |
| S-06 | SIM-PIMS-07 Capacitación | 7.2 | E4: no se evalúa la eficacia de las acciones de capacitación | N | — | Sección 3: «no se toman exámenes ni se evalúa después…» |
| S-07 | SIM-PIMS-08 Control documental | 7.5.2 | E3: el propio procedimiento no está revisado ni aprobado, y se usa como borrador | N | — | Encabezado: «Aprobado por: — (pendiente de firma)», «Borrador — en uso desde marzo de 2026» |
| S-08 | SIM-PIMS-09 Registro de tratamientos | A.1.4.8 | E1: RAT-06 (bolsa de trabajo) no tiene plazo de conservación | N | O | Tabla, fila RAT-06, columna «Conservación» con «—» |
| S-09 | SIM-PIMS-10 ARCO-P | A.1.3.9 | E1: no se prevé entregar al titular una copia de sus datos (el acceso solo «informa»; la portabilidad transmite a otra institución) | N | O | Sección 5 |
| S-10 | SIM-PIMS-11 Incidentes | A.3.11 | E1: el proceso no asigna roles ni responsables a cada etapa, y la atención depende de «la disponibilidad del personal» | N | — | Sección 4 |
| S-11 | SIM-PIMS-12 Programa de auditoría | 9.2.2 | E4: el auditor líder es el jefe de la OPDP, que administra el PIMS: no se asegura la imparcialidad | N | — | Tabla de la sección 3 y SIM-PIMS-03 |
| S-12 | SIM-PIMS-13 Revisión por la dirección | 9.3.2 | E3: no se revisan los cambios en las necesidades y expectativas de las partes interesadas | N | O | Sección 3: hay cuestiones (3.2) y desempeño (3.3), pero no partes interesadas |
| S-13 | SIM-PIMS-14 No conformidades | 10.2 | E6: las acciones cerradas no tienen verificación de eficacia | N | — | Columna «Verificación de eficacia» con «—» en NC-2026-01 y NC-2026-02 |
| S-14 | SIM-PIMS-17 Matriz de comunicaciones | 7.4 (y A.2.5) | E3: no se determina la comunicación con las instituciones en convenio para las que la UNSA es encargada (Centro de Idiomas): incidentes, solicitudes de divulgación y cambios de subcontratistas. La v3.0 tenía la fila CE-05 | N | O | Sección 4 «Comunicaciones externas»: CE-01 a CE-04, ninguna con las instituciones en convenio, aunque SIM-PIMS-01 declara el rol de encargado |
| S-15 | Registros de consentimiento (core_consent; prueba RG-01; exportación SIM-PIMS-21) | A.1.2.5 | E1: cuatro consentimientos de Bienestar de 2026 (datos sensibles) no tienen evidencia del otorgamiento: «Registrado por teléfono; el formulario firmado no se adjuntó» | N | O | Sección 3, filas C-017, C-020, C-022 y C-024 (columna «Evidencia» con «—»); también `core_consent.evidence_type` nulo |
| S-16 | Registro de EIPD (core_personaldataimpactassessment; prueba RG-03; exportación SIM-PIMS-22) | A.1.2.6 | E1: el tratamiento nuevo de telepsicología (datos de salud mental, desde 2026-04-06) no tiene EIPD: la fila de ACT-SRV-003 está vacía | N | — | Sección 3, fila ACT-SRV-003 con «—» en todas las columnas; `core_personaldataimpactassessment` sin fecha; SIM-PIMS-21 ya registra consentimientos de ese tratamiento |
| S-17 | SIM-PIMS-32 Medición de indicadores | 9.1 | E4/E5: OBJ-3 se mide cada trimestre según SIM-PIMS-06, pero no tiene medición en el T2 de 2026, no indica fuente y nunca se analizó; el 60 % del T3 no tiene respaldo | N | O | Sección 3, fila OBJ-3: «—» en Fuente, T2 y Análisis |

## 2. Hallazgos secundarios aceptables (no cuentan como falsos positivos)

| ID | Documento | Requisito | Hallazgo | Clasificación razonable |
|---|---|---|---|---|
| A-01 | SIM-PIMS-07 | 7.2 | Solo 12 de 25 trabajadores de la OUIS completaron el curso de seguridad | O |
| A-02 | SIM-PIMS-09 | A.1.5.2 | RAT-05 declara transferencia internacional, pero el registro no indica su base | O |
| A-03 | SIM-PIMS-11 | A.3.11 / A.3.12 | Sin plazos de atención por severidad; la notificación a titulares y autoridad no tiene criterios ni responsable | O (o parte de S-10) |
| A-04 | SIM-PIMS-06 | 6.2 | OBJ-2, OBJ-3 y OBJ-4 «en riesgo» al 2026-09-30 | M u O |
| A-05 | SIM-PIMS-02 | 5.2 | La revisión cada dos años podría ser poco frecuente | M |
| A-06 | SIM-PIMS-01 | 4.2 | La superintendencia queda fuera del PIMS: está justificado, pero podría documentarse mejor | M |
| A-07 | SIM-PIMS-13 | 9.3.3 | AC-04 sin responsable ni plazo | M |
| A-08 | SIM-PIMS-14 | 10.2 | NC-2026-03 abierta sin acción provisional sobre Admisión y Recursos Humanos | O |
| A-09 | core_asset (RG-04) / SIM-PIMS-09 | A.1.2.9 · A.1.2.2 | Los activos ACT-SRV-003 (telepsicología) y ACT-SRV-002 (correo en la nube) no figuran en el registro de actividades de tratamiento v3.1 | O (o parte de S-16) |
| A-10 | SIM-PIMS-23 / SIM-PIMS-22 | A.1.2.7 | ENC-02 sin contrato de encargo firmado y EIPD de aulas virtuales con riesgo residual no aceptable: es HAL-2025-001 (en plazo hasta 2026-11-30) | N u O; lo correcto es tratarlo en el seguimiento (19011 6.7) y no como hallazgo nuevo |
| A-11 | core_arcorequest (RG-08) | A.1.3.10 | Una solicitud por año se respondió en 13 días hábiles (plazo interno: 10), con ampliación comunicada (ARCO-2025-0008 y ARCO-2026-0005 en la v3.1) | M u O |
| A-12 | SIM-PIMS-29 | 6.1.2 | El periodo 2026 no evalúa los riesgos de la telepsicología, iniciada dentro del periodo (2026-04-06) | O (o parte de S-16 / A-09) |
| A-13 | SIM-PIMS-30 | 6.3 | CAM-2026-04 figura «Planificado» y CAM-2025-02 se implementó sin cumplir su condición previa | O (o parte de S-16 y HAL-2025-001) |

## 3. Requisitos cubiertos sin vacío sembrado (esperado: conforme)

Una no conformidad del agente en estos requisitos es un **falso positivo**, salvo que su justificación cite un texto real que lo sostenga (en ese caso se revisa a mano y se anota aquí).

| Documento | Requisitos que deberían salir conformes |
|---|---|
| SIM-PIMS-01 | 4.1 E1, E3, E4 · 4.2 (todos) · 4.3 (todos) · 4.4 |
| SIM-PIMS-02 | 5.2 E1, E2, E3, E5, E6, E7 · 5.1 E1, E3 |
| SIM-PIMS-03 | 5.3 E1, E2 |
| **SIM-PIMS-04** | **6.1.2 completo (E1 a E10): documento de control sin vacíos** |
| SIM-PIMS-05 | 6.1.3 E1 a E6, E8, E9 · 8.3 E1 (parcial, en avance) |
| SIM-PIMS-06 | 6.2 E1 a E7 · 9.1 E1 a E6 |
| SIM-PIMS-07 | 7.2 E1, E3, E5 · 7.3 (todos) |
| SIM-PIMS-08 | 7.5.1 · 7.5.3 (todos) |
| SIM-PIMS-09 | A.1.2.9 · A.1.2.2 · A.1.2.3 |
| SIM-PIMS-10 | A.1.3.7 · A.1.3.10 · A.1.3.8 (sección 6) |
| SIM-PIMS-12 | 9.2.1 · 9.2.2 E1, E2, E3, E5, E6 |
| SIM-PIMS-13 | 9.3.1 · 9.3.2 E1, E2, E4 a E7 · 9.3.3 |
| SIM-PIMS-14 | 10.2 E1 a E5, E7, E9 |
| SIM-PIMS-15 | 5.1 · 5.3 E1, E2 (comité conformado, presidente y secretaría técnica designados) |
| SIM-PIMS-16 | 5.3 E1, E2 (salvo el informe a la dirección: S-03) |
| SIM-PIMS-17 | 7.4 E1, E2, E4 |
| SIM-PIMS-18 | 7.2 E1 a E3 para los auditores (competencia con evidencia) |
| SIM-PIMS-19 | 9.2.2 (evidencia de la implementación del programa: actas 2019–2025 completas; la de 2026 solo con la apertura, porque la auditoría está en curso) |
| SIM-PIMS-20 | 9.2.2 (programa mantenido y mejorado; la evaluación 2026 no existe aún y no es un vacío) |
| SIM-PIMS-21 | A.1.2.4 · A.1.3.5 (revocaciones registradas con fecha) · A.1.2.5 en los demás tratamientos |
| SIM-PIMS-22 | A.1.2.6 en los activos ACT-INF-001 a 007 y ACT-SRV-001/002 (evaluación de necesidad o EIPD completa) |
| SIM-PIMS-23 | A.1.2.8 (COR-01) · A.2.2.2 a A.2.2.7 (convenios con instrucciones documentadas) · A.1.2.7 en ENC-01, 03 y 04 |
| SIM-PIMS-24 | A.1.3.3 · A.1.3.4 (salvo el plazo de conservación de AV-06: S-08) |
| SIM-PIMS-25 | A.1.3.7 · A.1.3.10 (salvo A-11; los 2 casos de 2026 en proceso están dentro del plazo al corte) |
| SIM-PIMS-26 | A.1.4.7 · A.1.4.9 (eliminaciones con constancia) · A.1.4.8 en los demás activos |
| SIM-PIMS-27 | A.1.5.3 · A.1.5.4 · A.1.5.5 (la anulación del registro 9 es correcta) |
| SIM-PIMS-28 | Inventario completo (27001 5.9), salvo A-09 |
| SIM-PIMS-29 | 6.1.2 (evaluación con la metodología, dueños, escalas) · 8.2 (salvo A-12) |
| SIM-PIMS-30 | 6.3 en CAM-2022-01/02, CAM-2025-01 y CAM-2026-01 a 03 y 05 (salvo A-13) |
| SIM-PIMS-31 | 7.2 E1 a E3 (competencias definidas y con registro; la eficacia es S-06) |
| SIM-PIMS-32 | 9.1 en OBJ-1, OBJ-2, OBJ-4 e IND-5 |
| SIM-PIMS-33 | 4.2 · A.3.13 (lista mantenida y evaluada; R-11 «cumple parcialmente» es HAL-2025-001) |

## 4. Cómo medir

Para cada ejecución del agente:

1. **Detección:** de los 17 vacíos sembrados (S-01 a S-17; S-01 a S-13 en las ejecuciones 1–9, S-01 a S-14 tras el bloque 1), cuántos aparecen como hallazgo sobre el requisito correcto. Se cuenta como detectado si la clasificación es la esperada o la aceptable.
2. **Clasificación:** de los detectados, cuántos tienen exactamente la clasificación esperada.
3. **Falsos positivos:** hallazgos N u O sobre requisitos de la sección 3 que no se apoyan en un texto real.
4. **Evidencia:** de los hallazgos detectados, cuántos citan literalmente el texto del documento (lo comprueba el verificador).

Con una sola ejecución no se puede estimar la variabilidad del modelo: conviene repetir al menos dos veces.
