# Plantillas del agente de evidencias y auditoría

Formatos que usa el agente para entregar sus resultados. Están **calcados de los campos del módulo Auditorías del Sistema PIMS-UNSA** (Anexo 02, tablas `core_audit`, `core_auditchecklistitem`, `core_auditfinding` y `core_auditactionplan`) y de lo que pide la cláusula 9.2.2 de ISO/IEC 27701:2025, para que lo producido se pueda cargar en unsa.27k.pe campo por campo.

> **Provisionales:** si el docente entrega plantillas propias para este tipo de agente, reemplazan a estas. Basta con ajustar los archivos de esta carpeta y el formato de las skills.

> **Desde el agente v0.8**, estos archivos de trabajo se acompañan de los formularios oficiales llenos: FOR-PIMS-10-A3, A4 y A5, en borrador y en versión revisada por el equipo (ver `formularios/README.md`, «Relación con `formatos_salida_agente/`»).

| Plantilla | Para qué | Campos del Sistema PIMS-UNSA que alimenta |
|---|---|---|
| `programa_auditoria.md` | Programa anual (9.2.2) | — (documento; se sube a Gestión Documental) |
| `plan_auditoria.md` | Plan de una auditoría | `core_audit`: código, tipo, nombre, alcance, objetivo, fechas, auditor líder, equipo, áreas, estado |
| `lista_verificacion.md` | Requisitos a verificar y evidencia encontrada | `core_auditchecklistitem`: proceso, norma, requisito, evidencia textual, código de requisito de origen |
| `hallazgos.md` | Hallazgos clasificados | `core_auditfinding`: clasificación N / O / M, descripción, evidencia |
| `plan_accion.md` | Acciones correctivas por hallazgo | `core_auditactionplan`: acción, responsable, fecha compromiso, estado, avance |
| `informe_auditoria.md` | Informe final para la dirección | — (documento; se sube a Gestión Documental) |

Desde el agente v0.5 (paso E), cada ejecución también entrega `carga_BD-PIMS-UNSA.sql`, con los ítems, hallazgos y planes de acción listos para insertar en `core_auditchecklistitem`, `core_auditfinding` y `core_auditactionplan` según las convenciones C2–C8 (`bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`):

| Resultado del agente | Etiqueta en `textual_evidence` (C3) |
|---|---|
| Conforme | `[CUMPLE]` |
| O | `[PARCIAL]` |
| N | `[NO CUMPLE]` |
| M | `[CUMPLE]` (con oportunidad de mejora en el hallazgo) |
| Sin evidencia | `[SIN EVIDENCIA]` |
| Seguimiento de un hallazgo anterior | `[EFICAZ]`, `[NO EFICAZ]` o `[EN PLAZO]` (C5) |

Los hallazgos se numeran `HAL-AAAA-NNN` en orden N, O, M; los que reabren uno anterior llevan «reabre HAL-…» en la descripción (C4, C5). Las citas llevan la versión del documento (`SIM-PIMS-09 v3.10`) y los nombres de personas se cambian por cargos (C8). También entrega `programa_auditoria.md` (programa plurianual, 9.2.2) y `seguimiento.md`.

Valores permitidos (según el Anexo 02):

- Tipo de auditoría: **I** Interna · **E** Externa.
- Estado de la auditoría: **P** Planificada · **R** En curso · **C** Cerrada.
- Clasificación del hallazgo: **N** No conformidad · **O** Observación · **M** Oportunidad de mejora.
- Estado de la acción: **O** Abierta · **P** En progreso · **C** Cerrada. Avance de 0 a 100.
