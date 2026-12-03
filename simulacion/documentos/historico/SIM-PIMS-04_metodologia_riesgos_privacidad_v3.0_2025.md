# Metodología de evaluación de riesgos de privacidad

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, correos y cifras son ficticios.

| Campo | Valor |
|---|---|
| Código | SIM-PIMS-04 |
| Versión | 3.0 |
| Fecha de aprobación | 2025-06-16 |
| Elaborado por | Oficina de Protección de Datos Personales (OPDP) |
| Aprobado por | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0158-2025-CPSI |
| Clasificación | Uso interno |

## 1. Propósito

Definir cómo se identifican, analizan y evalúan los riesgos de privacidad de los tratamientos de datos personales de la Universidad, según la cláusula 6.1.2 de ISO/IEC 27001, con los requisitos adicionales de la cláusula 5 de ISO/IEC 27701:2019.

## 2. Cuándo se evalúa

- Una vez al año, en el periodo de riesgos definido en la plataforma PIMS (periodo 2025: abril a junio).
- Cuando se planifique un tratamiento nuevo o un cambio significativo en uno existente.
- Después de un incidente de seguridad o privacidad de nivel alto.

## 3. Identificación

1. Para cada actividad del registro de tratamientos (SIM-PIMS-09) se identifican los riesgos para la **privacidad de los titulares** y los riesgos de **seguridad de la información**.
2. Se usan como referencia los catálogos de amenazas y vulnerabilidades de la plataforma PIMS.
3. Cada riesgo tiene un **dueño**: el dueño del proceso al que pertenece el tratamiento (ver SIM-PIMS-03).

## 4. Análisis

Cada riesgo se analiza con dos dimensiones, en la escala de 1 a 4 de la matriz 4×4 activa en la plataforma PIMS:

**Consecuencia:** se valora el mayor de dos efectos:

| Nivel | Para la Universidad | Para los titulares |
|---|---|---|
| 1 Leve | Sin impacto legal ni reputacional | Molestia menor, reversible |
| 2 Moderada | Reclamo individual; costo menor | Pérdida de tiempo o de control sobre sus datos |
| 3 Grave | Procedimiento sancionador posible; impacto reputacional local | Daño económico, discriminación o exposición de datos sensibles |
| 4 Muy grave | Sanción probable; impacto nacional | Daño a la integridad física, psicológica o patrimonial difícil de revertir |

**Probabilidad:** 1 Rara (menos de una vez en 5 años), 2 Posible (una vez en 2 a 5 años), 3 Probable (una vez al año), 4 Casi segura (varias veces al año). Se estima con datos de incidentes previos y la opinión del dueño del proceso, no con supuestos del peor caso.

**Nivel de riesgo** = Consecuencia × Probabilidad (1 a 16).

## 5. Evaluación y criterios de aceptación

| Nivel | Rango | Criterio | Quién acepta |
|---|---|---|---|
| Bajo | 1–3 | Aceptable sin tratamiento adicional | Dueño del proceso |
| Medio | 4–6 | Aceptable con controles existentes y seguimiento | Dueño del proceso |
| Alto | 8–9 | Requiere tratamiento en el periodo | CPSI |
| Extremo | 12–16 | Requiere tratamiento inmediato; puede suspenderse el tratamiento | CPSI y Rectorado |

Los riesgos se comparan con estos criterios y se **priorizan** por nivel; ante el mismo nivel, primero los que afectan datos sensibles.

## 6. Coherencia de los resultados

Para que evaluaciones repetidas den resultados coherentes y comparables:

- se usan siempre la misma escala, la misma matriz y las mismas definiciones;
- la OPDP revisa en una sesión de calibración las valoraciones de todos los dueños de proceso antes de cerrar el periodo;
- los cambios a esta metodología se aplican al periodo siguiente, nunca a uno en curso.

## 7. Registros

Los resultados de cada periodo se conservan en el módulo de Riesgos de la plataforma PIMS (evaluación, matriz y tratamiento) y en el informe de evaluación de riesgos del periodo, firmado por la OPDP.

## Anexo 1. Evaluación de impacto en la privacidad del tratamiento de datos de salud (Bienestar)

Resumen de la evaluación aprobada el 2020-09-15 y actualizada en 2022 (A.7.2.5): finalidad y necesidad del tratamiento de datos de salud y socioeconómicos, riesgos para los titulares (exposición de datos sensibles, discriminación), medidas (acceso restringido al personal de salud, archivo con llave, consentimiento expreso) y riesgo residual medio aceptado por el CPSI.

## Anexo 2. Riesgos de privacidad del correo institucional en la nube

Evaluación hecha tras la migración del correo a un servicio en la nube (2024-03) y el incidente INC-2024-001: buzones compartidos mal configurados (R-01 del periodo 2025, nivel medio), transferencia de datos al proveedor (contrato de encargo vigente) y controles de configuración revisados cada semestre por la OTI.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2019-09-02 | Metodología inicial (matriz 4x4). |
| 1.1 | 2020-09-15 | Anexo 1: evaluación de impacto del tratamiento de datos de salud (HAL-2019-E02). |
| 2.0 | 2022-08-15 | Revisión del ciclo 2: estructura del ROF 2022 (OTI) y oficial de datos personales por encargo. Actualiza la evaluación de impacto de Bienestar. |
| 2.1 | 2025-02-28 | Anexo 2: riesgos del correo institucional en la nube (HAL-2024-002). |
| 3.0 | 2025-06-16 | Revisión del ciclo 3: creación de la OPDP y reglamento D.S. N.° 016-2024-JUS. |
