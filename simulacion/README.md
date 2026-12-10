# Simulación: documentos sintéticos del PIMS de la UNSA (2019–2026)

Documentos **ficticios** que simulan la información documentada del PIMS de la Universidad Nacional de San Agustín de Arequipa a lo largo de ocho años. Sirven para:

1. cargar datos sintéticos en el Sistema PIMS-UNSA (módulo Gestión Documental), en coordinación con los demás grupos;
2. probar el agente de evidencias y auditoría con documentos cuyo contenido conocemos.

Cada documento lleva el rótulo **«DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA»**. No son documentos oficiales de la UNSA; las personas, cargos, resoluciones, correos (`@unsa-simulada.example`) y cifras son inventados. No contienen datos personales reales.

## Contenido

| Ruta | Qué es |
|---|---|
| `documentos/SIM-PIMS-nn_…_v3.1_2026.md` | Las 14 versiones **vigentes** (v3.1, 2026): la evidencia que audita AUD-2026-001 |
| `documentos/historico/` | Las 71 versiones anteriores (2019–2025), `…_vX.Y_AAAA.md`, y `INDICE_versiones_vigentes_por_anio.md` |
| `generar_documentos_SIM-PIMS_2019-2026.py` | Genera las 190 versiones (33 documentos; SIM-PIMS-29 a 33 del bloque 4, gestión del PIMS; SIM-PIMS-15 a 20 agregados el 2026-12-09, bloques 1 y 2 de formularios; SIM-PIMS-21 a 28, registros del Anexo A, en el bloque 3 desde `bd_pims_unsa/registros_anexo_a_datos.py`). Lee `bd_pims_unsa/simulacion_2019_2026_datos.py`, la misma fuente que la BD-PIMS-UNSA, de modo que cada versión coincide con `core_documentversion` y con los hallazgos y las acciones de cada año |
| `registros/` | Exportaciones de tablas de la BD-PIMS-UNSA (SIM-PIMS-21, 22, 25, 27 y 28, con su `historico/`): formularios poblados de demostración. **El agente no las lee como evidencia documental**: audita esos registros con consultas a la BD (`agente/registros.py`) |
| `plan_AUD-2026-001.json` | Plan de la auditoría 2026 que la app carga por defecto (alcance según SIM-PIMS-01 v3.1, auditor líder según SIM-PIMS-12 v3.1) |
| `clave/` | Vacíos sembrados y clave de la historia. **No se envía al modelo** y el agente se niega a leerla |

Para regenerar: `python simulacion/generar_documentos_SIM-PIMS_2019-2026.py` (desde `EntregaAuditoria/`). Reescribe `documentos/` completo: no editar los documentos a mano, sino el generador o el módulo de datos.

## Versiones

La versión mayor es el ciclo trienal (1 = 2019, 2 = 2022, 3 = 2025) y la menor, la revisión anual (`3.10` se lee «3.1»). Las auditorías 2019–2025 usaron ISO/IEC 27701:2019; la v3.1 de 2026 es la reescritura por la transición a ISO/IEC 27701:2025, y AUD-2026-001 es la primera auditoría con la edición 2025.

| Código | Documento | Requisitos que evidencia (ISO/IEC 27701:2025) |
|---|---|---|
| SIM-PIMS-01 | Contexto y alcance del PIMS | 4.1–4.4 |
| SIM-PIMS-02 | Política de privacidad de la información | 5.1, 5.2 |
| SIM-PIMS-03 | Roles, responsabilidades y autoridades | 5.3 |
| SIM-PIMS-04 | Metodología de evaluación de riesgos de privacidad | 6.1.2, 8.2 |
| SIM-PIMS-05 | Plan de tratamiento de riesgos y declaración de aplicabilidad | 6.1.3, 8.3 |
| SIM-PIMS-06 | Objetivos de privacidad e indicadores | 6.2, 9.1 |
| SIM-PIMS-07 | Programa de capacitación y concienciación | 7.2, 7.3 |
| SIM-PIMS-08 | Procedimiento de control de la información documentada | 7.5 |
| SIM-PIMS-09 | Registro de actividades de tratamiento | A.1.2.9, A.1.2.2, A.1.2.3, A.1.4.8, A.1.5.2 |
| SIM-PIMS-10 | Procedimiento ARCO-P | A.1.3.7, A.1.3.9, A.1.3.10 |
| SIM-PIMS-11 | Procedimiento de gestión de incidentes | A.3.11, A.3.12 |
| SIM-PIMS-12 | Programa de auditoría interna | 9.2 |
| SIM-PIMS-13 | Acta de revisión por la dirección | 9.3 |
| SIM-PIMS-14 | Registro de no conformidades y acciones correctivas | 10.2 |

## Vacíos sembrados

La v3.1 tiene **vacíos sembrados a propósito** para comprobar si el agente los detecta (`clave/clave_simulacion.md`). Varios son **regresiones**: la versión anterior, en `historico/`, sí cumplía, y la reescritura de 2026 lo perdió. Eso sirve para probar la comparación entre versiones (paso E). Las versiones históricas también reflejan los hallazgos de su año: por ejemplo, el RAT v1.0 de 2019 deja en blanco el plazo de conservación de RAT-06 (HAL-2019-001) y la v1.1 de 2020 lo corrige.

Antes de subirlos al Sistema PIMS-UNSA: coordinar con los líderes de los demás grupos (la base es compartida y hay un límite de documentos por empresa) y convertirlos a PDF.

**Revisión:** el equipo revisó la primera versión de los 14 documentos y de la clave (confirmación del 27-10-2026). La regeneración con la historia 2019–2026 (2026-12-02) **está pendiente del visto bueno del equipo**.
