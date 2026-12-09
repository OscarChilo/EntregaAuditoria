# Ejecuciones del agente de evidencias y auditoría — punto de control 2

**Fecha:** 2026-10-27 · **Modelo:** `gemini-3.5-flash-lite` · **Auditoría simulada:** AUD-2026-001 sobre los 14 documentos sintéticos (`simulacion/`) · **Requisitos:** 57 (30 cláusulas 4–10 + 27 controles del Anexo A)

> Revisión: medición automática contra la clave de la simulación y lectura de la IA (Claude). **El equipo indicó el 27-10-2026 que revisó los resultados de las ejecuciones 1 y 2 y está de acuerdo**; la decisión sobre cada hallazgo se registra en la aplicación (Auditoría → Hallazgos y revisión → `revision_equipo.csv`), que aún no tiene registros. Dos ejecuciones no bastan para estimar la variabilidad, y entre ellas cambió la plantilla de filas: no son repeticiones puras.

## 1. Las ejecuciones

| | Ejecución 1 | Ejecución 2 |
|---|---|---|
| Carpeta | `ejecucion1_20261027-184804_AUD-2026-001` | `ejecucion2_20261027-185150_AUD-2026-001` |
| SK-02 | v0.1 | v0.1.1 (plantilla con «E1 ? · E2 ?») |
| Llamadas | 8, todas completas, sin errores 503 | 8, todas completas, sin errores 503 |
| Tokens por llamada de SK-02 | ≈ 17 600–19 200 de entrada, 900–2 800 de salida | similar |
| Resultados (Conforme / N / O / M / Sin evidencia) | 36 / 9 / 11 / 0 / 1 | 44 / 4 / 6 / 0 / 3 |
| Hallazgos redactados (N / O / M) | 9 / 11 / 0 | 2 / 4 / 0 |
| **Vacíos sembrados detectados** | **9 de 13** (6 con la clasificación exacta) | **4 de 13** (3 exactos) |
| No detectados, pero con alerta para el revisor | 4 de 4 | 6 de 9 |
| Posibles falsos positivos (por revisar) | 9 | 5 |
| Filas con alerta del verificador | 36 de 57 | 18 de 57 |

## 2. Qué funcionó

- **Orquestación completa:** el programa armó el alcance, dividió en 6 lotes, llamó a SK-02, SK-03 y SK-04, verificó cada paso y generó la lista de verificación, los hallazgos, los planes de acción y el informe en los formatos de GESTITEL (también en CSV).
- **Detecciones estables en las dos ejecuciones:** 6.1.3 (plan sin aprobar), 7.2 (no se evalúa la eficacia de la capacitación), A.1.4.8 (bolsa de trabajo sin plazo de conservación) y 9.3.2 (sin partes interesadas en la revisión por la dirección).
- **La clave nunca se envió al modelo** (comprobado en lo enviado).

## 3. Problemas encontrados

1. **Formato de los elementos (ejecución 1):** en los lotes del Anexo A y de las cláusulas 9–10, el modelo escribió la definición de cada elemento en lugar de su estado. Corregido con la plantilla v0.1.1; en la ejecución 2 ya no ocurrió.
2. **Carácter «|» dentro de las citas (ejecución 2):** desplazó columnas. El lector reconstruye la fila y lo registra como observación de formato.
3. **«Conforme» apoyado en citas inventadas o recortadas (ejecución 2):** por ejemplo, en 5.2 se cita «…mejora continua del PIMS», que la política no dice, y en 4.1 «Sección 3. Cuestiones internas» como prueba de que se evaluó el cambio climático. Es el error más grave, porque oculta no conformidades.
4. **Variabilidad alta:** de 9 a 4 detecciones. Con solo dos ejecuciones, y con un cambio de plantilla entre ellas, no se puede separar el efecto de la plantilla del azar del modelo.
5. **SK-04 confunde la clasificación (ejecución 1):** escribe «11 oportunidades de mejora (O)» cuando O son observaciones. El verificador de SK-04 no lo detecta; hay que revisarlo en el informe.
6. **«Sin evidencia» incoherente:** el modelo marca «Sin evidencia» aunque indica dónde buscó (A.1.3.9, 7.4); por la regla, debería ser N. El verificador lo alerta.

## 4. Mitigación aplicada (sin cambiar resultados del modelo)

Se agregó una **alerta del verificador** en la lista de verificación: «Revisar: Conforme apoyado en cita no literal» y «Revisar: resultado incoherente con sus elementos». Con ella, el revisor humano ve **10 de los 13 vacíos** en la ejecución 2 (4 detectados + 6 alertados) y **13 de 13** en la ejecución 1. El costo: revisar 18 a 36 filas de 57.

Las respuestas originales (`llamadas/*_respuesta.md`) no se modificaron: las dos ejecuciones se volvieron a procesar sin llamar a Gemini (`--reprocesar`) después de corregir el lector y agregar las alertas.

## 5. Lectura

- El agente **sirve como asistente con revisión obligatoria**, no como auditor autónomo: deja pasar no conformidades con citas inventadas, y la detección cambia mucho entre ejecuciones.
- El valor está en la combinación de **propuesta del modelo + verificación de citas + revisión humana guiada por alertas**.
- Opciones para mejorar (no aplicadas): una segunda pasada de SK-02 solo sobre las filas con alerta; comparar con `gemini-3.8-flash`; repetir 3 ejecuciones con la misma versión para medir la variabilidad.

## 6. Ejecución 3 — verificación con el Anexo A completo (agente v0.2)

| | Ejecución 3 (`ejecucion3_20261027-193724_AUD-2026-001`) |
|---|---|
| Alcance | 108 requisitos: cláusulas 4–10 (30) y los 78 controles del Anexo A, con A.2 y A.3 parafraseados (`skill/comun/anexo_a_tablas_a2_a3.md`) |
| Llamadas | 11 (9 de SK-02, 1 de SK-03, 1 de SK-04), todas completas, sin errores 503 |
| Vacíos sembrados detectados | **7 de 13** (6 con la clasificación exacta); no detectados con alerta: 4 de 6 |
| Por zona | Cláusulas 4–10: 7 de 10 · Anexo A: 0 de 3 (A.1.4.8, A.1.3.9 y A.3.11 salieron «Conforme») |
| Posibles falsos positivos | 21, por revisar. Muchos parecen hallazgos reales que la clave no previó porque el alcance ahora incluye controles que los documentos no tratan (p. ej., A.1.5.3 países de destino no documentados; A.3.24 copias de seguridad no probadas; A.1.2.4 proceso de consentimiento no documentado) |
| Citas de SK-02 | 169 literales, 40 no literales, 5 en otro documento |

**Lectura:** el agente es más fiable en las cláusulas del sistema de gestión que en los controles del Anexo A, donde tiende a aceptar evidencia general como suficiente. La revisión humana guiada por las alertas sigue siendo necesaria. Las ejecuciones 1 y 2 se conservan con su alcance original (57 requisitos) y se reprocesan sin cambios.

## 7. Ejecución 4 — segunda pasada y resultado ajustado (agente v0.3)

| | Ejecución 4 (`ejecucion4_20261105-013023_AUD-2026-001`) |
|---|---|
| Cambios | Segunda pasada de SK-02 sobre las filas con alerta (`skill/sk02/revision.md`) y **resultado ajustado por el verificador** (un «Conforme» o «M» apoyado en citas que no están en el documento se recalcula tratando esos elementos como «Falta») |
| Llamadas | 14 (9 reutilizadas tras un corte de internet; se reanudó con `--reanudar`) |
| Filas revisadas en la segunda pasada | 39 · cambiaron respecto de la primera pasada: 26 |
| Vacíos sembrados detectados | **9 de 13** (primera pasada de esta misma ejecución: 6 de 13) |
| Resultados finales | Conforme 36 · N 52 · O 14 · M 2 · Sin evidencia 4 |
| Posibles falsos positivos | **56** (ejecución 3: 21): 30 vienen de la primera pasada del modelo, 15 de la segunda pasada (9 eran «Sin evidencia» y pasaron a N) y 11 del ajuste del verificador |

**Lectura:** las mejoras recuperaron 3 vacíos sembrados (6.2, A.1.4.8 y 9.2.2), pero también convirtieron en no conformidad requisitos que los documentos tratan con citas parafraseadas (p. ej., 6.1.2, cuyo documento no tiene vacíos) y controles que ningún documento trata (Tablas A.2 y A.3), que deberían quedar como «Sin evidencia». Hay que equilibrar detección y precisión antes de adoptar la v0.3 como versión por defecto.


## 8. Ejecución 5 — citas aproximadas y regla de ausencia total (agente v0.3.1)

| | Ejecución 5 (`ejecucion5_20261105-074150_AUD-2026-001`) |
|---|---|
| Cambios | El verificador acepta **citas aproximadas** (≥ 85 % de las palabras en orden, con un bloque continuo de al menos la mitad) y aplica la **regla de ausencia total**: si el modelo no encontró evidencia de ningún elemento y la norma no exige información documentada, el resultado es «Sin evidencia», no «N» |
| Llamadas | 13 (se reanudó varias veces con `--reanudar` por errores 503 del modelo y un corte de conexión; empezó a las 07:41 y terminó a las 17:38) |
| Filas revisadas en la segunda pasada | 2 llamadas de revisión |
| Vacíos sembrados detectados | **8 de 13** · clasificación exacta 7 de 13 (primera pasada: 5 de 13) |
| Resultados finales | Conforme 40 · N 12 · O 12 · M 0 · Sin evidencia 44 |
| Posibles falsos positivos | **15** (ejecución 4: 56; ejecución 3: 21) |
| Hallazgos (SK-03 v0.1) | 13 propuestos, todos N; 3 filas mal formadas descartadas por el verificador (quedan 10) y 12 resultados N/O sin hallazgo |

**Lectura:** la v0.3.1 redujo los falsos positivos de 56 a 15 con una detección similar (8 frente a 9; con una sola ejecución la diferencia no es concluyente). El punto débil pasó a ser SK-03: con tablas Markdown y agrupación libre, el modelo omitió resultados y rompió filas.

## 9. Ejecución 6 — temperatura 0,2 y SK-03 en JSON (agente v0.4)

| | Ejecución 6 (`ejecucion6_20261105-194848_AUD-2026-001`) |
|---|---|
| Cambios | **Temperatura 0,2** en todas las llamadas y **SK-03 v0.2**: el programa arma un hallazgo por cada resultado N/O/M (número, clasificación, requisito y fecha) y el modelo solo redacta, en JSON con esquema fijo |
| Llamadas | 12, sin errores 503 (19:48 a 19:51) |
| Filas revisadas en la segunda pasada | 12 · cambiaron: 8 |
| Vacíos sembrados detectados | **4 de 13** · clasificación exacta 4 de 13 (primera pasada: 3 de 13) |
| Resultados finales | Conforme 43 · N 7 · O 19 · M 1 · Sin evidencia 37 |
| Posibles falsos positivos | **21** (ejecución 5: 15) |
| Hallazgos (SK-03 v0.2) | **27 de 27** resultados N/O/M redactados en una sola llamada, sin filas mal formadas; 6 citas para revisar y 1 responsable que no figura en los documentos |

**Lectura:** el cambio de SK-03 funcionó (cobertura completa, sin errores de formato). La detección bajó a 4 de 13: SK-02 no cambió en esta versión salvo la temperatura, y el modelo calificó como «Conforme» requisitos que en la ejecución 5 marcó N u O. Con una sola ejecución no se puede separar el efecto de la temperatura de la variación normal del modelo (con la v0.1, las ejecuciones 1 y 2 dieron 9 y 4 de 13).

## 10. Ejecución 7 — temperatura baja solo en SK-03 (agente v0.4.1)

| | Ejecución 7 (`ejecucion7_20261105-195436_AUD-2026-001`) |
|---|---|
| Cambios | SK-02 y SK-04 vuelven a la temperatura del modelo; la temperatura 0,2 queda solo en la redacción de SK-03 (JSON) |
| Llamadas | 14, sin errores 503 (19:54 a 19:57) |
| Filas revisadas en la segunda pasada | 31 · cambiaron: 23 |
| Requisitos con resultado | 107 de 108 (A.3.4 quedó sin fila en la respuesta del lote; el verificador lo registra) |
| Vacíos sembrados detectados | **8 de 13** · clasificación exacta 5 de 13 (primera pasada: 3 de 13) |
| Resultados finales | Conforme 33 · N 14 · O 19 · M 1 · Sin evidencia 39 |
| Posibles falsos positivos | **22** (ejecución 5: 15; ejecución 6: 21) |
| Hallazgos (SK-03 v0.2) | **34 de 34** resultados N/O/M redactados en una sola llamada; 11 citas de la evidencia para revisar (abreviadas con «[…]» o tomadas de otro documento) |

**Lectura:** al devolver SK-02 a la temperatura del modelo, la detección volvió a 8 de 13, como en la ejecución 5; la caída de la ejecución 6 fue compatible con el efecto de la temperatura baja, aunque con pocas ejecuciones no se puede descartar la variación del modelo. SK-03 v0.2 mantuvo la cobertura completa. Los falsos positivos (22) quedan entre los de la ejecución 3 (21) y la 5 (15).

### Resumen de las ejecuciones

| Ejecución | Agente | Detectados | Exactos | Posibles falsos positivos | Hallazgos redactados / resultados N-O-M |
|---|---|---|---|---|---|
| 3 | v0.2 | 7 de 13 | — | 21 | 29 (agrupados) |
| 4 | v0.3 | 9 de 13 | 6 | 56 | 65 |
| 5 | v0.3.1 | 8 de 13 | 7 | 15 | 10 de 24 |
| 6 | v0.4 | 4 de 13 | 4 | 21 | 27 de 27 |
| 7 | v0.4.1 | 8 de 13 | 5 | 22 | 34 de 34 |
| 8 | v0.5.0 (reprocesada) | 7 de 13 | 3 | 21 | — |
| 9 | v0.5.1 | 8 de 13 | 4 | 21 | — |

## 11. Ejecuciones 8 y 9 — BD-PIMS-UNSA, historia 2019–2026 y seguimiento (agente v0.5)

> Desde la ejecución 8 los 14 documentos de 2026 son la **v3.1** regenerada en el paso D (8 de los 13 vacíos son
> regresiones respecto de la v3.0). Las ejecuciones 1–7 usaron los documentos anteriores: no se comparan directamente.

| | Ejecución 8 (`ejecucion8_20261202-215757_AUD-2026-001`) | Ejecución 9 (`ejecucion9_20261202-222400_AUD-2026-001`) |
|---|---|---|
| Agente / modelo | v0.5.0, gemini-3.5-flash-lite (reprocesada con v0.5.1: filas de 5 columnas) | v0.5.1, gemini-3.5-flash-lite (15 llamadas, sin errores) |
| Vacíos sembrados detectados | 7 de 13 · exactos 3 | **8 de 13** · exactos 4 |
| No detectados | S-02, S-03, S-06, S-07, S-09, S-10 | S-05, S-07, S-09, S-10, S-11 |
| Posibles falsos positivos | 21 | 21 |
| Seguimiento de HAL-2025 (esperado: 001 EN PLAZO, 002/003/E02 NO EFICAZ, E01 EFICAZ) | 4 de 5 (E01 salió NO EFICAZ por cita no literal) | 3 de 5 (002 salió EFICAZ por juicio del modelo; E01 NO EFICAZ por cita con 79 % de coincidencia < 85 %) |

**Lectura:** las reglas sin IA del seguimiento (EN PLAZO y acción vencida) acertaron siempre; los errores son de juicio
o de cita del modelo liviano. La variación entre ejecuciones sigue siendo alta (con el mismo total cambian 4 vacíos).
S-11 no detectado por requisito en la 9 sí aparece por el seguimiento (HAL-2025-003 se reabre); la medición actual no
lo cuenta. La ejecución con `gemini-3.8-flash` no se pudo hacer el 2026-12-02 (503 por saturación de Google).

## 12. Ejecuciones 10–19: registros (v0.7.x) y paso F

Desde la ejecución 10, el conjunto tiene 28 documentos, registros de la BD y 17 vacíos.

| Ejecuciones | Agente | Detectados de 17 | Exactos | Posibles FP | Seguimiento de 5 |
|---|---|---|---|---|---|
| 10 | v0.7.0 | 11 | 8 | 20 | 3 |
| 11–13 | v0.7.1 (en desarrollo) | 15 / 13 / 14 | — | 26 / 37 / 20 | 4 |
| 14–16 | v0.7.1 | 11.0 (10–12) | 9.7 | 23.3 | 4 |
| **17–19** | **v0.7.2 (medición final)** | **13.0 (12–14)** | **11.7** | **26.0 (15–33)** | **4** |

El consolidado de las ejecuciones 14–16 está en `docs/medicion_paso_F_v0.7.1.md` y el de las 17–19 en `docs/medicion_paso_F_v0.7.2.md`. La lectura, la revisión de los falsos positivos y las limitaciones están en `docs/medicion_paso_F.md`.
