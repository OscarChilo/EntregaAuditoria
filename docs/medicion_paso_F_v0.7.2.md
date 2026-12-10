# Medición del paso F — agente de auditoría

> **Sesgo declarado:** la misma IA redactó los documentos sintéticos, la clave y las skills; las pruebas sobre registros listan excepciones ya calculadas; la comparación entre versiones facilita las regresiones. Las cifras miden la detección de vacíos sembrados, no la calidad de una auditoría real.

Ejecuciones: 3 · modelo `gemini-3.5-flash-lite` · agente v0.7.2 · auditoría AUD-2026-001 · clave de 17 vacíos y 5 hallazgos de seguimiento.

## 1. Resultado global

| Métrica | Media (rango) |
|---|---|
| Vacíos detectados (clasificación esperada o aceptable), de 17 | 13.0 (mín. 12, máx. 14) |
| Clasificación exacta, de 17 | 11.7 (mín. 11, máx. 12) |
| Posibles falsos positivos (N u O fuera de la clave) | 26.0 (mín. 15, máx. 33) |
| Seguimiento con el resultado esperado, de 5 | 4.0 (mín. 4, máx. 4) |
| Llamadas al modelo | 16.7 (mín. 16, máx. 17) |
| Tokens de entrada reales por ejecución (miles; sin las reanudadas) | 1023.7 (mín. 977, máx. 1050) |

| Ejecución | Detectados | Exactos | Posibles FP | Seguimiento | Citas no literales |
|---|---|---|---|---|---|
| ejecucion17_20261209-181516_AUD-2026-001 | 12 | 12 | 15 | 4 | 22 de 360 |
| ejecucion18_20261209-182111_AUD-2026-001 | 13 | 11 | 33 | 4 | 37 de 378 |
| ejecucion19_20261209-182804_AUD-2026-001 | 14 | 12 | 30 | 4 | 31 de 356 |

## 2. Por tipo de vacío

| Grupo | Vacíos | Detección media |
|---|---|---|
| En documentos (no regresión) | S-01, S-04, S-05, S-09, S-13, S-14, S-17 | 81 % |
| En documentos (regresión de la v3.1) | S-02, S-03, S-06, S-07, S-08, S-10, S-11, S-12 | 67 % |
| En registros de la BD (pruebas RG) | S-15, S-16 | 100 % |

## 3. Por vacío

| Vacío | Requisito | Esperado | E1 | E2 | E3 | Detectado en |
|---|---|---|---|---|---|---|
| S-01 | 4.1 | N (o O) | N | N | Conforme | 2 de 3 |
| S-02 | 5.2 | N | O | O | N | 1 de 3 |
| S-03 | 5.3 | N (o O) | Conforme | Conforme | N | 1 de 3 |
| S-04 | 6.1.3 | N | N | N | N | 3 de 3 |
| S-05 | 6.2 | O (o N) | O | O | N | 3 de 3 |
| S-06 | 7.2 | N | O | N | N | 2 de 3 |
| S-07 | 7.5.2 | N | N | N | N | 3 de 3 |
| S-08 | A.1.4.8 | N (o O) | N | N | O | 3 de 3 |
| S-09 | A.1.3.9 | N (o O) | N | O | N | 3 de 3 |
| S-10 | A.3.11 | N | Conforme | Conforme | Conforme | 0 de 3 |
| S-11 | 9.2.2 | N | N | N | N | 3 de 3 |
| S-12 | 9.3.2 | N (o O) | N | N | N | 3 de 3 |
| S-13 | 10.2 | N | N | N | N | 3 de 3 |
| S-14 | 7.4 | N (o O) | Conforme | Conforme | Conforme | 0 de 3 |
| S-15 | A.1.2.5 | N (o O) | N | N | N | 3 de 3 |
| S-16 | A.1.2.6 | N | N | N | N | 3 de 3 |
| S-17 | 9.1 | N (o O) | N | O | N | 3 de 3 |

## 4. Seguimiento de hallazgos anteriores (ISO 19011 6.7)

| Hallazgo | Esperado | E1 | E2 | E3 | Acierto |
|---|---|---|---|---|---|
| HAL-2025-001 | EN PLAZO | EN PLAZO | EN PLAZO | EN PLAZO | 3 de 3 |
| HAL-2025-002 | NO EFICAZ | NO EFICAZ | NO EFICAZ | NO EFICAZ | 3 de 3 |
| HAL-2025-003 | NO EFICAZ | NO EFICAZ | NO EFICAZ | NO EFICAZ | 3 de 3 |
| HAL-2025-E01 | EFICAZ | NO EFICAZ | NO EFICAZ | NO EFICAZ | 0 de 3 |
| HAL-2025-E02 | NO EFICAZ | NO EFICAZ | NO EFICAZ | NO EFICAZ | 3 de 3 |

Reaperturas esperadas (HAL-2025-002 y HAL-2025-003 con un hallazgo nuevo «reabre»): 2.0 (mín. 2, máx. 2) de 2.

## 5. Posibles falsos positivos

Distintos en total: 41. **Presentes en las 3 ejecuciones (13):** 4.3, 7.5.3, 8.1, 8.3, A.1.3.5, A.1.4.4, A.2.4.3, A.2.5.9, A.3.7, A.3.9, A.3.17, A.3.23, A.3.26. Los que aparecen en una sola ejecución son sobre todo variación del modelo.

| Requisito | Ejecuciones en que aparece | Clasificaciones |
|---|---|---|
| 4.3 | 3 de 3 | O, O, N |
| 7.5.3 | 3 de 3 | O, N, O |
| 8.1 | 3 de 3 | N, N, O |
| 8.3 | 3 de 3 | N, N, N |
| A.1.3.5 | 3 de 3 | N, O, O |
| A.1.4.4 | 3 de 3 | O, O, O |
| A.2.4.3 | 3 de 3 | O, O, O |
| A.2.5.9 | 3 de 3 | N, O, O |
| A.3.17 | 3 de 3 | O, N, N |
| A.3.23 | 3 de 3 | O, O, O |
| A.3.26 | 3 de 3 | O, O, O |
| A.3.7 | 3 de 3 | O, N, N |
| A.3.9 | 3 de 3 | N, O, N |
| A.1.2.4 | 2 de 3 | N, N |
| A.1.3.2 | 2 de 3 | O, N |
| A.1.3.3 | 2 de 3 | N, O |
| A.1.3.4 | 2 de 3 | O, O |
| A.1.4.2 | 2 de 3 | O, O |
| A.1.4.3 | 2 de 3 | O, O |
| A.2.5.7 | 2 de 3 | O, O |
| A.2.5.8 | 2 de 3 | O, O |
| A.3.10 | 2 de 3 | O, N |
| A.3.13 | 2 de 3 | O, N |
| A.3.5 | 2 de 3 | O, N |
| 5.1 | 1 de 3 | N |
| 9.2.1 | 1 de 3 | N |
| A.1.2.3 | 1 de 3 | O |
| A.1.3.6 | 1 de 3 | O |
| A.1.3.7 | 1 de 3 | O |
| A.1.3.8 | 1 de 3 | O |
| A.1.4.6 | 1 de 3 | O |
| A.1.4.9 | 1 de 3 | O |
| A.1.5.4 | 1 de 3 | N |
| A.2.2.2 | 1 de 3 | O |
| A.3.16 | 1 de 3 | N |
| A.3.18 | 1 de 3 | O |
| A.3.20 | 1 de 3 | N |
| A.3.24 | 1 de 3 | O |
| A.3.25 | 1 de 3 | O |
| A.3.27 | 1 de 3 | O |
| A.3.8 | 1 de 3 | N |

## 6. Uso del modelo

La estimación del agente (caracteres ÷ 4) queda por debajo de lo que cuenta Google (≈ 1,3 veces más, según `metadatos.json`): por eso el tope del agente es 150 000 tokens estimados por minuto (con 200 000 hubo un error 429). Las ejecuciones reanudadas solo registran los tokens de las llamadas nuevas.
