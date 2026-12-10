# BD-PIMS-UNSA — Convenciones de registro del Agente de Auditoría

> **Para qué sirve:** el esquema de la BD-PIMS-UNSA no tiene columnas para algunas cosas que piden ISO 19011:2026 e ISO/IEC 27701:2025 9.2. Estas convenciones las resuelven **sin modificar la base de datos**: solo definen cómo se llenan los campos de texto que ya existen.
> **Las aplican:** el Agente de Auditoría (SK-02 a SK-04), el script de carga del paso D y el equipo auditor cuando revisa.
> **Base:** `BD-PIMS-UNSA_Modelo_de_datos.md` y el esquema de referencia `InformeInformacion/GESTITEL_Referencia_BD_PIMS/` (Anexo 02). Versión 1.0 — 2026-12-02 — propuesta pendiente de aprobación del equipo.

## Resumen

| N.° | Qué falta en el esquema | Convención |
|---|---|---|
| C1 | Tabla del programa de auditoría | El programa = filas de `core_audit` de 2019 a 2028, con un patrón de código, nombre y objetivo |
| C2 | Columna de criterios (edición de la norma) | `core_auditchecklistitem.standard` con un valor de una lista cerrada |
| C3 | Resultado de cada ítem de la lista | Etiqueta al inicio de `textual_evidence` |
| C4 | Enlace hallazgo → requisito e identificador estable | `description` empieza con `HAL-AAAA-NNN · [requisito] · ítem n` |
| C5 | Enlace entre hallazgos de años distintos | Ítem «Verificación de HAL-…» en la auditoría siguiente; «reabre HAL-…» si no fue eficaz |
| C6 | Versiones menores de documentos | Versión mayor = ciclo trienal (2019, 2022, 2025, 2028); menor = revisión anual (3.10 = «3.1») |
| C7 | Personas del equipo auditor | Solo cargos y nombres sintéticos; usuarios sintéticos para `created_by_id` |
| C8 | Datos personales en textos libres | Prohibidos en hallazgos, evidencias y planes |

---

## C1. Programa de auditoría = conjunto de filas de `core_audit`

ISO 19011 cl. 5 y 27701 9.2.2 piden un programa. El Sistema PIMS-UNSA solo tiene auditorías sueltas, así que el **programa plurianual** se forma con las filas de `core_audit`. Sus objetivos, riesgos y recursos quedan en el documento FOR-PIMS-10-A1, guardado en `core_document`.

| Campo | Regla | Ejemplo |
|---|---|---|
| `audit_code` | `AUD-AAAA-001` = auditoría **interna** anual · `AUD-AAAA-002` = auditoría **externa** del ciclo trienal (2019, 2022, 2025; la próxima, 2028) | AUD-2025-002 |
| `audit_type` | `I` para la interna · `E` para la externa | E |
| `name` | `Auditoría {interna\|externa} del PIMS {AAAA} — {norma principal}` | Auditoría interna del PIMS 2026 — ISO/IEC 27701:2025 |
| `objective` | Objetivo + línea final `Criterios: …` (edición de la norma, ley, documentos internos) | … Criterios: ISO/IEC 27701:2025; Ley N.° 29733 y reglamento; FOR-PIMS-06 v3.10 |
| `scope` | Procesos y cláusulas o controles cubiertos | Admisión, Matrícula; cl. 4–10; A.1.2–A.1.4 |
| `involved_areas` | Unidades del organigrama separadas por «;», **con el nombre vigente ese año** (OUIS hasta 2021; OTI desde 2022) | Dirección de Admisión; Oficina de Tecnologías de la Información |
| `status` | Años pasados: `C` · año en curso: `R` · años futuros: `P` | 2026: R |

**Auditoría externa (E):** simula la auditoría de certificación o recertificación de cada ciclo de 3 años {{la duración del ciclo viene de ISO/IEC 17021-1 y está por verificar; esa norma no está en la carpeta}}. El Agente de Auditoría **no la produce**: la lee como insumo, y sus hallazgos se siguen igual que los internos (C5). Es coherente con FOR-PIMS-10 §9: el agente no certifica.

## C2. Criterios en cada ítem de la lista

`core_auditchecklistitem.standard` toma **solo** estos valores:

| Valor | Cuándo |
|---|---|
| `ISO/IEC 27701:2019` | Auditorías de 2019 a 2025 (la edición 2025 se publicó en 2025-10, después de la auditoría interna de 2025) |
| `ISO/IEC 27701:2025` | Desde AUD-2026-001. En AUD-2025-002 solo para verificar el plan de transición |
| `ISO/IEC 27001:2013` / `ISO/IEC 27001:2022` | Filas comunes de la matriz de brecha y controles A.3 (seguridad) |
| `Ley N.° 29733` | Artículos de la ley o de su reglamento |
| `Documento interno` | Requisitos propios de la UNSA (p. ej., FOR-PIMS-00 §4) |
| `Seguimiento ISO 19011 6.7` | Verificación de un hallazgo anterior (C5) |

`source_requirement_code` (hasta 10 caracteres) lleva el código **en la numeración de esa edición**:
- `6.1.2.c` o `P-6.1.2.d` para las cláusulas (matriz de brecha);
- `A.1.2.6` para los controles de 2025;
- `A.7.2.5` para los controles de 2019;
- `Art. 18` o `DS016-2024` para la ley o su reglamento.

La equivalencia entre ediciones está en FOR-PIMS-06 y en la matriz de integración §4.

## C3. Resultado de cada ítem

El Sistema PIMS-UNSA no tiene una columna de resultado. `textual_evidence` empieza con una etiqueta y sigue con la cita:

```
[CUMPLE] SIM-PIMS-09 v3.00 §3.2: «El registro de tratamientos se revisa cada semestre…» (pág. 4)
[PARCIAL] …   [NO CUMPLE] …   [SIN EVIDENCIA] No se encontró documento ni registro en la BD-PIMS-UNSA.   [NO APLICA] Motivo…
```

- La cita siempre lleva **código del documento + versión (C6) + sección o página**, o la tabla de la BD-PIMS-UNSA y su código de registro (p. ej., `core_incident INC-014`).
- `[NO CUMPLE]` y `[SIN EVIDENCIA]` deben originar un hallazgo (C4) o la justificación de por qué no.

## C4. Hallazgo: identificador estable y enlace al requisito

`core_auditfinding` no tiene código ni llave hacia el ítem o el requisito, y `position` puede cambiar si se reordena la lista. Por eso `description` **empieza siempre** así:

```
HAL-2026-003 · [A.1.3.3 | ISO/IEC 27701:2025] · ítem 12 — No se informa a los postulantes la finalidad del tratamiento…
```

| Parte | Regla |
|---|---|
| `HAL-AAAA-NNN` | Año de la auditoría + correlativo de 3 dígitos dentro de esa auditoría. Se asigna al crear el hallazgo y **no cambia nunca**. En una auditoría externa: `HAL-AAAA-E01`. |
| `[requisito \| edición]` | Mismo código y edición que el ítem de origen (C2) |
| `ítem n` | `position` del ítem en la lista al momento de crear el hallazgo, solo como referencia |

- `classification` = N / O / M, con los criterios de FOR-PIMS-10 §6.1.
- `evidence` = la misma cita del ítem (C3).
- El plan de acción (`core_auditactionplan.action_plan`) no repite el código, porque ya cuelga del hallazgo por llave foránea.

## C5. Seguimiento entre auditorías (19011 6.7; 27701 10.2 d)

No hay llave entre los hallazgos de años distintos. El enlace se hace con el código HAL:

1. **Al planificar** la auditoría del año siguiente, el agente lista los hallazgos con acciones abiertas o cerradas sin verificar. Lo hace con `core_auditfinding` + `core_auditactionplan` y busca el texto `HAL-` en `description`.
2. **Por cada uno agrega un ítem:**
   - `standard = Seguimiento ISO 19011 6.7`;
   - `source_requirement_code` = el requisito original;
   - `requirement = Verificación de HAL-2025-003: {descripción breve}`.
3. **Resultado en `textual_evidence`:**
   - `[EFICAZ]` → el hallazgo se da por cerrado (FOR-PIMS-10-A5);
   - `[EN PLAZO]` → la acción sigue abierta y su plazo no ha vencido: no se cierra ni se reabre; se vuelve a verificar en la auditoría siguiente;
   - `[NO EFICAZ]` → se crea un hallazgo nuevo con `description` = `HAL-2026-002 · reabre HAL-2025-003 · [requisito] · ítem n — …`.
4. **Estado del hallazgo** (no hay columna; se **deriva** así):

| Estado | Condición |
|---|---|
| Abierto | Alguna acción en `O` o `P` |
| Pendiente de verificación | Todas las acciones en `C`, sin ítem `[EFICAZ]` posterior |
| Cerrado | Hay un ítem `[EFICAZ]` en una auditoría posterior |
| Reabierto | Existe un hallazgo posterior con «reabre HAL-…» |

Este cálculo alimenta FOR-PIMS-10-A5 §2 y la meta `audit_overdue_actions` de `core_dashboardtarget`.

## C6. Versiones de los documentos del PIMS

**Ciclo trienal:** la versión **mayor** se emite en el año de la auditoría externa del ciclo, cuando se revisa a fondo todo el sistema. Las versiones **menores** salen de las revisiones anuales tras cada auditoría interna.

| Año | Versión | Hecho que la origina |
|---|---|---|
| 2019 | **1.0** | Implementación del PIMS (ISO/IEC 27701:2019) + auditoría externa |
| 2020, 2021 | 1.1, 1.2 | Revisiones tras la auditoría interna |
| 2022 | **2.0** | Recertificación + reorganización del ROF 2022 (ISO/IEC 27001:2022 se publica en 2022-10; su transición se hace en 2023) |
| 2023, 2024 | 2.1, 2.2 | Revisiones anuales |
| 2025 | **3.0** | Recertificación + creación de la OPDP + reglamento D.S. N.° 016-2024-JUS (ISO/IEC 27701:2025 se publica en 2025-10) |
| 2026, 2027 | 3.1, 3.2 | 3.1 = adecuación de los documentos a ISO/IEC 27701:2025 (2026 = año actual de la simulación) |
| 2028 | **4.0** | Próxima recertificación (fuera de la simulación) |

**Las ediciones de las normas caen cerca de los ciclos** (27701:2019 en 2019-08, 27001:2022 en 2022-10, 27701:2025 en 2025-10), pero la versión mayor la marca el **ciclo**, no la norma: una edición publicada a fin de año se adopta en la versión menor siguiente. Un documento que no cambia en un año conserva su versión.

**En el Sistema PIMS-UNSA** (`core_documentversion.version`, numeric(5,2)):
- **Equivalencia:** 1.0 → `1.00` · 1.1 → `1.10` · 3.1 → `3.10`. Se usan dos decimales para que 3.10 no se confunda con 3.01.
- **Carga:** la aplicación suma 1.00 cuando se sube un archivo desde la interfaz. Por eso las versiones de la simulación las **escribe el script de carga** (paso D) con el valor exacto.
- **Uso real:** si se usara la interfaz, el número menor tendría que ir en `change_summary`. Es una limitación conocida; no se modifica el software.
- **Erratas:** no generan número propio. Se registran en `change_summary` de la siguiente versión menor.

## C7. Personas

- `lead_auditor` y `audit_team`: `Nombre sintético (cargo, unidad)`. Ejemplo: `Auditor Líder 01 (Especialista, Unidad de Acreditación y Mejora Continua)`.
- **Usuarios sintéticos** para `created_by_id` (obligatorio): uno por rol, con correo `@unsa-simulada.example`. Se crean en el paso D junto con el CAP sintético (paso C).
- **Imparcialidad** (FOR-PIMS-10 §5): el script de carga comprueba que el auditor no pertenezca a una unidad de `involved_areas`.

## C8. Datos personales

- **En los textos libres** (`description`, `evidence`, `textual_evidence`, `action_plan`, `responsible`) solo van cargos, unidades, códigos de registro y conteos. Nunca nombres, DNI, correos ni datos de titulares. Es la misma regla que aplica el Sistema PIMS-UNSA a su bitácora (`core_securitylog.detail`).
- **Evidencia de tablas con datos personales** (`core_incident`, `core_arcorequest`, `core_consent`): se cita el **código** del registro (INC-014, ARCO-2025-0031) y el campo verificado, no su contenido.
- **Gemini** recibe solo lo que cumple esta regla (CLAUDE.md: nivel gratuito).

## Aplicación en el Agente de Auditoría v0.5 (paso E, 2026-12-02)

| Convención | Cómo la aplica el agente |
|---|---|
| C1 | `agente/programa.py` arma el programa plurianual con las filas de `core_audit` y propone las auditorías hasta la próxima recertificación |
| C2 | Ítems de AUD-2026-001 con `standard = ISO/IEC 27701:2025`; los de seguimiento, `Seguimiento ISO 19011 6.7` |
| C3 | Conforme → `[CUMPLE]` · O → `[PARCIAL]` · N → `[NO CUMPLE]` · M → `[CUMPLE]` · Sin evidencia → `[SIN EVIDENCIA]`; la versión del documento se agrega a cada cita (`SIM-PIMS-09 v3.10`) |
| C4 | `HAL-AAAA-NNN` en orden N, O, M, asignado una vez después de redactar los hallazgos |
| C5 | Acción abierta con plazo posterior al fin de la auditoría → `[EN PLAZO]`; abierta y vencida → `[NO EFICAZ]` (regla del programa). Acciones cerradas → SK-02 verifica la eficacia en los documentos vigentes. Si el requisito del hallazgo anterior coincide con un hallazgo nuevo, se une a él («reabre») en lugar de duplicarlo |
| C7 | El auditor líder se muestra como «cargo, unidad» en el programa |
| C8 | `agente/bd.py` cambia los nombres sintéticos por el cargo en hallazgos, evidencias, planes y seguimiento antes de escribir `carga_BD-PIMS-UNSA.sql` |
