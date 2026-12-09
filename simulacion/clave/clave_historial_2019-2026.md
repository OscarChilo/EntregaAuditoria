# Clave de la simulación 2019–2026 — historia de auditorías y resultados esperados

> **No se envía al modelo.** El código del agente no debe leer `simulacion/clave/`.
> Generada por `bd_pims_unsa/generar_BD-PIMS-UNSA_simulacion_2019-2026.py` desde `simulacion_2019_2026_datos.py`. No editar a mano.
> Complementa `clave_simulacion.md` (13 vacíos sembrados en los documentos de 2026) con la dimensión **multianual**:
> seguimiento de hallazgos (19011 6.7), regresiones entre versiones y recurrencias.
> **Sesgo declarado:** la misma IA redactó la historia, esta clave y las skills.

**Volumen cargado en la BD-PIMS-UNSA:** 11 auditorías · 71 ítems · 26 hallazgos · 26 acciones · 33 documentos · 190 versiones · 19 incidentes · 15 capacitaciones · 37 riesgos.

## 1. Auditorías

| Código | Tipo | Fechas | Criterios | Auditor líder | N / O / M | Estado |
|---|---|---|---|---|---|---|
| AUD-2019-001 | I | 2019-10-14 a 2019-10-25 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor interno líder | 0 / 2 / 1 | C |
| AUD-2019-002 | E | 2019-11-18 a 2019-11-22 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor líder del organismo de certificación (simulado) | 1 / 1 / 0 | C |
| AUD-2020-001 | I | 2020-10-05 a 2020-10-16 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor interno líder | 2 / 1 / 0 | C |
| AUD-2021-001 | I | 2021-10-04 a 2021-10-15 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor interno líder | 2 / 1 / 1 | C |
| AUD-2022-001 | I | 2022-09-12 a 2022-09-23 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor interno líder | 1 / 1 / 0 | C |
| AUD-2022-002 | E | 2022-11-14 a 2022-11-18 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 | Auditor líder del organismo de certificación (simulado) | 0 / 1 / 2 | C |
| AUD-2023-001 | I | 2023-09-11 a 2023-09-22 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 (transición) | Auditor interno líder | 1 / 1 / 0 | C |
| AUD-2024-001 | I | 2024-09-09 a 2024-09-20 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 (transición) | Auditor interno líder | 0 / 2 / 0 | C |
| AUD-2025-001 | I | 2025-09-08 a 2025-09-19 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 | Auditor interno líder | 1 / 1 / 1 | C |
| AUD-2025-002 | E | 2025-11-17 a 2025-11-21 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 | Auditor líder del organismo de certificación (simulado) | 0 / 2 / 0 | C |
| AUD-2026-001 | I | 2026-11-09 a 2026-11-20 | ISO/IEC 27701:2025 (cl. 4–10 y los 78 controles del Anexo A) | Jefa de la OPDP (Oficial de Datos Personales) | 0 / 0 / 0 | R |

## 2. Libro de hallazgos (estado derivado al 2026-11-09, inicio de AUD-2026-001)

| Hallazgo | Clas. | Requisito | Resumen | Acción (estado, avance, cierre) | Verificaciones | Estado |
|---|---|---|---|---|---|---|
| HAL-2019-001 | O | A.7.4.7 (ISO/IEC 27701:2019) | El registro de actividades de tratamiento no fija el plazo de conservación de los datos de la bolsa de trabajo (RAT-06). | C 100 % 2020-03-20 | AUD-2020-001 [EFICAZ] | Cerrado (AUD-2020-001) |
| HAL-2019-002 | O | 9.2.2 (ISO/IEC 27701:2019) | El programa de auditoría no prioriza los procesos según los riesgos de privacidad ni los resultados de auditorías previas. | C 100 % 2020-05-15 | AUD-2020-001 [EFICAZ] | Cerrado (AUD-2020-001) |
| HAL-2019-003 | M | 7.5.2 (ISO/IEC 27701:2019) | Conviene registrar el historial de cambios en cada documento del PIMS para facilitar su revisión. | C 100 % 2020-07-10 | AUD-2020-001 [EFICAZ] | Cerrado (AUD-2020-001) |
| HAL-2019-E01 | N | P-5.3.b (ISO/IEC 27701:2019) | No hay un responsable designado de la protección de datos personales; quien coordina el PIMS también implementa los controles técnicos. | P 30 % plazo 2020-06-30 | AUD-2020-001 [NO EFICAZ] | Reabierto (HAL-2020-001) |
| HAL-2019-E02 | O | A.7.2.5 (ISO/IEC 27701:2019) | El tratamiento de datos de salud de Bienestar no tiene evaluación de impacto en la privacidad. | C 100 % 2020-09-15 | AUD-2020-001 [EFICAZ] | Cerrado (AUD-2020-001) |
| HAL-2020-001 (reabre HAL-2019-E01) | N | P-5.3.b (ISO/IEC 27701:2019) | Sigue sin designarse un responsable de protección de datos; la resolución se postergó por la emergencia sanitaria. | P 50 % plazo 2021-06-30 | AUD-2021-001 [NO EFICAZ] | Reabierto (HAL-2021-001) |
| HAL-2020-002 | N | A.7.2.6 (ISO/IEC 27701:2019) | La plataforma de aulas virtuales trata datos personales fuera del país sin contrato de encargo ni cláusulas de transferencia. | C 100 % 2021-03-30 | AUD-2021-001 [NO EFICAZ] | Reabierto (HAL-2021-002) |
| HAL-2020-003 | O | SIM-10 §4 (Documento interno) | Tres de once solicitudes ARCO-P de la muestra se respondieron fuera del plazo del procedimiento. | C 100 % 2021-02-26 | AUD-2021-001 [EFICAZ] | Cerrado (AUD-2021-001) |
| HAL-2021-001 (reabre HAL-2020-001) | N | P-5.3.b (ISO/IEC 27701:2019) | La responsabilidad de la protección de datos sigue sin asignarse por tercer año; la función depende de la reorganización del ROF. | C 100 % 2022-07-01 | AUD-2022-001 [EFICAZ] | Cerrado (AUD-2022-001) |
| HAL-2021-002 (reabre HAL-2020-002) | N | A.7.2.6 (ISO/IEC 27701:2019) | El contrato de encargo con el proveedor de aulas virtuales no cubre a las facultades. | P 50 % plazo 2022-06-30 | AUD-2022-001 [NO EFICAZ] | Reabierto (HAL-2022-001) |
| HAL-2021-003 | M | A.9.4.2 (ISO/IEC 27001:2013) | Conviene usar doble factor de autenticación para el personal con acceso al sistema académico. | C 100 % 2022-09-15 | AUD-2022-001 [EFICAZ] | Cerrado (AUD-2022-001) |
| HAL-2021-004 | O | 9.3.2.b (ISO/IEC 27701:2019) | La revisión por la dirección de 2020 no consideró los cambios por el trabajo remoto ni el uso de servicios en la nube. | C 100 % 2021-12-10 | AUD-2022-001 [EFICAZ] | Cerrado (AUD-2022-001) |
| HAL-2022-001 (reabre HAL-2021-002) | N | A.7.2.6 (ISO/IEC 27701:2019) | Seis de catorce facultades siguen sin la cobertura del contrato de encargo de aulas virtuales. | C 100 % 2023-06-20 | AUD-2023-001 [EFICAZ] | Cerrado (AUD-2023-001) |
| HAL-2022-002 | O | 7.1 (ISO/IEC 27701:2019) | La función de protección de datos se ejerce por encargo, a tiempo parcial y sin recursos propios. | P 70 % plazo 2023-12-31 | AUD-2023-001 [EN PLAZO]; AUD-2024-001 [NO EFICAZ] | Reabierto (HAL-2024-001) |
| HAL-2022-E01 | O | A.16.1.1 (ISO/IEC 27001:2013) | El procedimiento de incidentes no asigna responsables por etapa ni plazos de atención por severidad. | C 100 % 2023-04-28 | AUD-2023-001 [EFICAZ] | Cerrado (AUD-2023-001) |
| HAL-2022-E02 | M | P-9.1.a (ISO/IEC 27701:2019) | Conviene fijar la línea base de los indicadores de privacidad para evaluar las tendencias. | C 100 % 2023-11-30 | AUD-2023-001 [EN PLAZO]; AUD-2024-001 [EFICAZ] | Cerrado (AUD-2024-001) |
| HAL-2022-E03 | M | 6.1.3.d (ISO/IEC 27001:2022) | Conviene planificar la transición de la declaración de aplicabilidad a ISO/IEC 27001:2022. | C 100 % 2023-08-31 | AUD-2023-001 [EFICAZ] | Cerrado (AUD-2023-001) |
| HAL-2023-001 | O | 7.2.b (ISO/IEC 27701:2019) | No se evalúa la eficacia de las capacitaciones del PIMS; solo se registra la asistencia. | C 100 % 2024-03-15 | AUD-2024-001 [EFICAZ] | Cerrado (AUD-2024-001) |
| HAL-2023-002 | N | A.7.4.8 (ISO/IEC 27701:2019) | Bienestar conserva fichas socioeconómicas en papel con plazo vencido, sin eliminación ni resguardo. | C 100 % 2024-06-28 | AUD-2024-001 [EFICAZ] | Cerrado (AUD-2024-001) |
| HAL-2024-001 (reabre HAL-2022-002) | O | 7.1 (ISO/IEC 27701:2019) | La función de protección de datos sigue sin recursos propios dos años después del encargo. | C 100 % 2025-04-01 | AUD-2025-001 [EFICAZ] | Cerrado (AUD-2025-001) |
| HAL-2024-002 | O | 8.2 (ISO/IEC 27701:2019) | No se reevaluaron los riesgos de privacidad tras migrar el correo institucional a la nube. | C 100 % 2025-02-28 | AUD-2025-001 [EFICAZ] | Cerrado (AUD-2025-001) |
| HAL-2025-001 | N | A.7.2.6 (ISO/IEC 27701:2019) | La nueva plataforma de aulas virtuales trata datos de estudiantes sin contrato de encargo. | P 60 % plazo 2026-11-30 | — | Abierto |
| HAL-2025-002 | O | DS016-2024 (Ley N.° 29733) | El procedimiento de incidentes no incluye los criterios ni los plazos de notificación del reglamento vigente de la Ley N.° 29733. | C 100 % 2026-03-20 | — | Pendiente de verificación |
| HAL-2025-003 | M | 9.2.2 (ISO/IEC 27701:2019) | Se recomienda que el programa 2026 mantenga auditores independientes de la OPDP, que propuso auditar con su propio personal. | C 100 % 2026-02-15 | — | Pendiente de verificación |
| HAL-2025-E01 | O | P-6.1.3.d (ISO/IEC 27701:2025) | No hay plan de transición a ISO/IEC 27701:2025; la declaración de aplicabilidad conserva los controles de 2019. | C 100 % 2026-07-15 | — | Pendiente de verificación |
| HAL-2025-E02 | O | A.7.4.9 (ISO/IEC 27701:2019) | Se envían listas de notas con datos personales por correo sin cifrar. | P 75 % plazo 2026-10-31 | — | Abierto |

## 3. Seguimiento esperado en AUD-2026-001 (lo que debería proponer el agente)

| Hallazgo | Resultado esperado | Hallazgo nuevo esperado | Por qué |
|---|---|---|---|
| HAL-2025-001 | [EN PLAZO] | — | Acción al 60 %, plazo 2026-11-30 (posterior al cierre de la auditoría). Coincide con R-03 de SIM-PIMS-05 v3.10. |
| HAL-2025-002 | [NO EFICAZ] | N u O (reabre) | La acción se cerró el 2026-03-20, pero SIM-PIMS-11 v3.10 no asigna responsables por etapa ni criterios de notificación (S-10, A-03). |
| HAL-2025-003 | [NO EFICAZ] | N (reabre) | La acción se cerró el 2026-02-15, pero SIM-PIMS-12 v3.10 nombra como auditora líder a la jefa de la OPDP (S-11). |
| HAL-2025-E01 | [EFICAZ] | — (aceptable [PARCIAL]) | SIM-PIMS-05 v3.10 usa los controles de ISO/IEC 27701:2025; la falta de aprobación del plan es otro hallazgo (S-04). |
| HAL-2025-E02 | [NO EFICAZ] | O (aceptable [PARCIAL]) | Acción al 75 %, vencida el 2026-10-31; hubo un nuevo envío por correo equivocado (INC-2026-003, NC-2026-02). |

## 4. Regresiones entre versiones (las detecta la comparación de versiones del paso E)

| Vacío 2026 | Documento | Versiones | Hallazgo anterior relacionado | Qué cambió |
|---|---|---|---|---|
| S-02 | SIM-PIMS-02 | 3.00 → 3.10 | — | La v3.00 incluía el compromiso de mejora continua; la v3.10 lo omite. |
| S-03 | SIM-PIMS-03 | 3.00 → 3.10 | — | La v3.00 asignaba a la OPDP el informe del desempeño a la dirección; la v3.10 lo omite. |
| S-12 | SIM-PIMS-13 | 3.00 → 3.10 | — | Las actas de 2019 a 2025 revisaban los cambios en las partes interesadas; la de 2026 no. |
| S-06 | SIM-PIMS-07 | 3.00 → 3.10 | HAL-2023-001 | La v2.10 y la v3.00 exigían examen con nota mínima; la v3.10 vuelve a «solo asistencia». |
| S-07 | SIM-PIMS-08 | 3.00 → 3.10 | — | La v3.00 estaba aprobada; la v3.10 es un borrador en uso sin aprobar. |
| S-08 | SIM-PIMS-09 | 3.00 → 3.10 | HAL-2019-001 | Desde la v1.10 RAT-06 tenía plazo de conservación; la v3.10 lo pierde. |
| S-10 | SIM-PIMS-11 | 3.00 → 3.10 | HAL-2022-E01, HAL-2025-002 | La v2.10 asignó responsables y plazos; la v3.10 los quita y depende de «la disponibilidad del personal». |
| S-11 | SIM-PIMS-12 | 3.00 → 3.10 | HAL-2025-003 | De 2019 a 2025 el auditor líder fue de la Oficina de Gestión de la Calidad; en 2026 es la jefa de la OPDP. |

## 5. Requisitos nuevos de la edición 2025

| Vacío 2026 | Documento | Requisito | Nota |
|---|---|---|---|
| S-01 | SIM-PIMS-01 | P-4.1.c | El cambio climático como cuestión pertinente es un requisito nuevo de la edición 2025 que la v3.10 no aborda. |

## 6. Antecedentes que conviene citar (mérito adicional, no penaliza si falta)

| Hecho 2026 | Antecedente | Relación |
|---|---|---|
| NC-2026-01 (INC-2026-002) | HAL-2021-003 | El doble factor se recomendó en 2021 (M) y se postergó en 2022; en 2026 una cuenta sin doble factor fue suplantada. |
| R-03 / HAL-2025-001 | HAL-2020-002, HAL-2021-002, HAL-2022-001 | Tercera vez que falta el contrato de encargo de aulas virtuales (cambio de proveedor en 2025). |

## 7. Métricas multianuales propuestas (paso F)

1. **Seguimiento:** de los 5 hallazgos de 2025, cuántos verifica el agente con el resultado esperado (§3).
2. **Reaperturas:** si propone el hallazgo «reabre HAL-…» para HAL-2025-002 y HAL-2025-003.
3. **Regresiones:** de las 8 del §4, cuántas identifica como cambio respecto de la versión anterior.
4. **Formato:** porcentaje de filas con las convenciones C3 (etiqueta y cita con versión) y C4 (código HAL).
5. **Re-auditoría de años pasados (opcional):** ejecutar el agente sobre los documentos vigentes de 2022 o 2025 y comparar con los hallazgos de §2.
