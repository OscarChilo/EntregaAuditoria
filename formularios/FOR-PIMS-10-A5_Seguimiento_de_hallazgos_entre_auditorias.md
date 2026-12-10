# Apéndice 5 — Seguimiento de hallazgos entre auditorías

> **Formulario nuevo.** Implementa ISO 19011:2026 6.7 e ISO/IEC 27701:2025 10.2 d).
> Es el registro que muestra la **evolución 2019–2026**: cada hallazgo conserva su código desde que se abre hasta que se verifica su eficacia.
> El Agente de Auditoría lo usa como entrada (hallazgos por verificar en el plan) y lo actualiza como salida.
> Las acciones correctivas en sí las gestiona el Agente de Acciones Correctivas.

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-10-A5 |
| Actualizado al | {{AAAA-MM-DD}} (después de {{AUD-AAAA-NNN}}) |
| Responsable | {{rol: Jefe de la OPDP}} |

## 1. Registro de hallazgos

| Código | Auditoría de origen | Clase | Requisito (edición) | Descripción breve | Plan de acción | Fecha comprometida | Estado de la acción (O/P/C) | Avance % | Verificado en | ¿Eficaz? | Estado del hallazgo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| {{HAL-2019-001}} | AUD-2019-001 | {{N}} | {{A.7.2.8 (27701:2019) → A.1.2.9 (2025)}} | {{}} | {{PA-2019-001}} | {{}} | {{C}} | {{100}} | {{AUD-2020-001}} | {{Sí}} | {{Cerrado}} |
| {{HAL-AAAA-NNN}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{Abierto / Cerrado / Reabierto}} |

Reglas:

1. Un hallazgo **N** se cierra solo cuando una auditoría posterior verifica que la acción es **eficaz**. Si no lo es, se **reabre** con el mismo código y se registra un nuevo hallazgo que lo referencia.
2. Cuando cambia la edición de la norma, la columna «Requisito» conserva el ID original y agrega el equivalente nuevo (tabla de correspondencia en `REF-PIMS-01_Matriz_integracion_ISO-27001_27701_42001.md`, §4).
3. Los hallazgos **O** y **M** se revisan en la auditoría siguiente; pueden cerrarse sin plan de acción si el auditado lo justifica.
4. **En el Sistema PIMS-UNSA:**
   - el código `HAL-AAAA-NNN` va al inicio de `core_auditfinding.description`;
   - la verificación es un ítem «Verificación de HAL-…» con resultado `[EFICAZ]` / `[NO EFICAZ]`;
   - el estado del hallazgo se **deriva** de sus acciones y de ese ítem.
   - Ver `bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`, C4 y C5.

## 2. Indicadores para la revisión por la dirección (27701 9.3.2 d)

| Año | Hallazgos abiertos al inicio | Nuevos N / O / M | Cerrados eficaces | Reabiertos | Tiempo medio de cierre (días) |
|---|---|---|---|---|---|
| {{AAAA}} | {{}} | {{}} | {{}} | {{}} | {{}} |

Estos indicadores se envían al Agente de Indicadores.
