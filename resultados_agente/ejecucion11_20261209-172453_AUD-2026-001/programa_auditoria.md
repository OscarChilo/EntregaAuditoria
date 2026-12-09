# Programa de auditoría plurianual del PIMS — propuesta del agente

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Propuesta calculada con la BD-PIMS-UNSA (sin IA). La aprueba la Oficina de Gestión de la Calidad y la revisa el comité (FOR-PIMS-10-A1). Fecha de corte: 2026-11-09.

Base: ISO 19011:2026 cl. 5 (programa basado en riesgos) e ISO/IEC 27701:2025 9.2.2. Convención C1: el programa es el conjunto de filas de `core_audit`; `AUD-AAAA-001` interna anual y `AUD-AAAA-002` externa del ciclo trienal.

## 1. Programa ejecutado

| Código | Tipo | Norma principal | Fechas | Auditor líder | Hallazgos N / O / M | Seguimientos (eficaz / no eficaz / en plazo) | Estado |
|---|---|---|---|---|---|---|---|
| AUD-2019-001 | Interna | ISO/IEC 27701:2019 | 2019-10-14 a 2019-10-25 | Auditor interno líder, Oficina Universitaria de Calidad (Acreditación) | 0 / 2 / 1 | 0 / 0 / 0 | Cerrada |
| AUD-2019-002 | Externa | ISO/IEC 27701:2019 | 2019-11-18 a 2019-11-22 | Auditor líder del organismo de certificación (simulado), Organismo de certificación (simulado) | 1 / 1 / 0 | 0 / 0 / 0 | Cerrada |
| AUD-2020-001 | Interna | ISO/IEC 27701:2019 | 2020-10-05 a 2020-10-16 | Auditor interno líder, Oficina Universitaria de Calidad (Acreditación) | 2 / 1 / 0 | 4 / 1 / 0 | Cerrada |
| AUD-2021-001 | Interna | ISO/IEC 27701:2019 | 2021-10-04 a 2021-10-15 | Auditor interno líder, Oficina Universitaria de Calidad (Acreditación) | 2 / 1 / 1 | 1 / 2 / 0 | Cerrada |
| AUD-2022-001 | Interna | ISO/IEC 27701:2019 | 2022-09-12 a 2022-09-23 | Auditor interno líder, Unidad de Acreditación y Mejora Continua | 1 / 1 / 0 | 3 / 1 / 0 | Cerrada |
| AUD-2022-002 | Externa | ISO/IEC 27701:2019 | 2022-11-14 a 2022-11-18 | Auditor líder del organismo de certificación (simulado), Organismo de certificación (simulado) | 0 / 1 / 2 | 0 / 0 / 0 | Cerrada |
| AUD-2023-001 | Interna | ISO/IEC 27701:2019 | 2023-09-11 a 2023-09-22 | Auditor interno líder, Unidad de Acreditación y Mejora Continua | 1 / 1 / 0 | 3 / 0 / 2 | Cerrada |
| AUD-2024-001 | Interna | ISO/IEC 27701:2019 | 2024-09-09 a 2024-09-20 | Auditor interno líder, Unidad de Acreditación y Mejora Continua | 0 / 2 / 0 | 3 / 1 / 0 | Cerrada |
| AUD-2025-001 | Interna | ISO/IEC 27701:2019 | 2025-09-08 a 2025-09-19 | Auditor interno líder, Unidad de Acreditación y Mejora Continua | 1 / 1 / 1 | 2 / 0 / 0 | Cerrada |
| AUD-2025-002 | Externa | ISO/IEC 27701:2019 | 2025-11-17 a 2025-11-21 | Auditor líder del organismo de certificación (simulado), Organismo de certificación (simulado) | 0 / 2 / 0 | 0 / 0 / 0 | Cerrada |
| AUD-2026-001 | Interna | ISO/IEC 27701:2025 | 2026-11-09 a 2026-11-20 | Jefa de la OPDP (Oficial de Datos Personales), Oficina de Protección de Datos Personales (OPDP) | 0 / 0 / 0 | 0 / 0 / 0 | En curso |

## 2. Hallazgos recurrentes (reabiertos)

Un hallazgo se reabre cuando la verificación de la auditoría siguiente no encuentra la acción eficaz (C5).

| Cadena | Estado del último | Tema |
|---|---|---|
| HAL-2019-E01 → HAL-2020-001 → HAL-2021-001 | Cerrado | No hay un responsable designado de la protección de datos personales; quien coordina el PIMS también implementa los controles técnicos. |
| HAL-2020-002 → HAL-2021-002 → HAL-2022-001 | Cerrado | La plataforma de aulas virtuales trata datos personales fuera del país sin contrato de encargo ni cláusulas de transferencia. |
| HAL-2022-002 → HAL-2024-001 | Cerrado | La función de protección de datos se ejerce por encargo, a tiempo parcial y sin recursos propios. |

**Hallazgos por verificar en la próxima auditoría:** HAL-2025-001 (abierto), HAL-2025-002 (pendiente de verificación), HAL-2025-003 (pendiente de verificación), HAL-2025-E01 (pendiente de verificación), HAL-2025-E02 (abierto).

## 3. Priorización de los procesos

Puntaje = riesgos del periodo «Periodo de evaluación 2026» sin cerrar (crítico 3, alto 2) + incidentes de los últimos 24 meses (1 c/u) + hallazgos abiertos o por verificar (2 c/u) + años desde la última auditoría del proceso (1 año: 1 · 2 o más: 2 · nunca: 3). Alta ≥ 6 · Media 3–5 · Baja < 3.

| Proceso | Riesgos altos/críticos | Incidentes (24 meses) | Hallazgos abiertos | Última auditoría | Puntaje | Prioridad |
|---|---|---|---|---|---|---|
| PR-S02 Gestión de tecnologías de la información y seguridad | R-05 (H) | INC-2025-001, INC-2026-001, INC-2026-002, INC-2026-003, INC-2026-006, INC-2026-007 | HAL-2025-001, HAL-2025-002 | 2025 | 13 | Alta |
| PR-O02 Matrícula y registro académico | R-03 (H), R-05 (H) | INC-2025-001, INC-2025-002, INC-2026-002, INC-2026-003 | HAL-2025-E02 | 2025 | 11 | Alta |
| PR-E01 Gestión del PIMS | — | — | HAL-2025-003, HAL-2025-E01 | 2025 | 5 | Media |
| PR-O03 Bienestar y salud universitaria | R-02 (C) | — | — | 2025 | 4 | Media |
| PR-O04 Seguimiento de egresados | R-04 (H) | — | — | 2020 | 4 | Media |
| PR-E02 Auditoría interna y mejora continua | — | — | — | nunca | 3 | Media |
| PR-O01 Admisión | — | INC-2026-005 | — | 2023 | 3 | Media |
| PR-O05 Gestión de la investigación | — | — | — | 2024 | 2 | Baja |
| PR-O06 Trámite documentario y atención de solicitudes ARCO-P | — | — | — | 2024 | 2 | Baja |
| PR-S01 Gestión del personal | — | INC-2026-002 | — | 2025 | 2 | Baja |
| PR-O07 Enseñanza de idiomas (Centro de Idiomas) | — | — | — | 2025 | 1 | Baja |

La asignación de riesgos e incidentes a procesos es por palabras clave (`agente/programa.py`, PALABRAS): el equipo auditor la revisa.

## 4. Propuesta de programa

| Código | Tipo | Criterios | Alcance y profundidad | Equipo |
|---|---|---|---|---|
| AUD-2027-001 | Interna | ISO/IEC 27701:2025 cl. 4–10 y Anexo A; Ley N.° 29733 y D.S. N.° 016-2024-JUS; documentos del PIMS | Todo el alcance del PIMS. Profundidad alta (muestreo de registros y entrevistas): PR-S02 Gestión de tecnologías de la información y seguridad; PR-O02 Matrícula y registro académico. Profundidad media: PR-E01 Gestión del PIMS; PR-O03 Bienestar y salud universitaria; PR-O04 Seguimiento de egresados; PR-E02 Auditoría interna y mejora continua; PR-O01 Admisión. Seguimiento de los hallazgos abiertos. | Auditor líder de la Oficina de Gestión de la Calidad, independiente de los procesos auditados (FOR-PIMS-10 §5); apoyo del agente de auditoría |
| AUD-2028-001 | Interna | ISO/IEC 27701:2025 cl. 4–10 y Anexo A; Ley N.° 29733 y D.S. N.° 016-2024-JUS; documentos del PIMS | Todo el alcance del PIMS. Profundidad alta (muestreo de registros y entrevistas): PR-S02 Gestión de tecnologías de la información y seguridad; PR-O02 Matrícula y registro académico. Profundidad media: PR-E01 Gestión del PIMS; PR-O03 Bienestar y salud universitaria; PR-O04 Seguimiento de egresados; PR-E02 Auditoría interna y mejora continua; PR-O01 Admisión. Seguimiento de los hallazgos abiertos. | Auditor líder de la Oficina de Gestión de la Calidad, independiente de los procesos auditados (FOR-PIMS-10 §5); apoyo del agente de auditoría |
| AUD-2028-002 | Externa (recertificación, ciclo 4) | ISO/IEC 27701:2025 cl. 4–10 y Anexo A; Ley N.° 29733 y D.S. N.° 016-2024-JUS; documentos del PIMS | Todo el alcance | Organismo de certificación. El agente no la produce: la lee como insumo y sigue sus hallazgos |

La priorización se recalcula cada año con el periodo de riesgos vigente; los procesos de prioridad alta deben auditarse cada año (FOR-PIMS-10-A1).
