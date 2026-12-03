---
id: SK-03
nombre: Redacción de hallazgos y planes de acción
version: 0.2
marco_de_referencia: ISO/IEC 27701:2025, 10.2
archivos:
  plantillas:
    - ../../formatos_salida_agente/hallazgos.md
    - ../../formatos_salida_agente/plan_accion.md
---

# SK-03 — Redacción de hallazgos y planes de acción

## 1. Propósito

Redactar, para el módulo Auditorías del Sistema PIMS-UNSA, un hallazgo y su plan de acción por cada resultado N, O o M de SK-02.

## 2. Activación

Se usa cuando el agente entrega la tabla «Hallazgos a redactar». El programa ya asignó a cada fila su **N.°**, su **clasificación** (la de SK-02) y su **requisito**, con los elementos en «Falta» o «Contradicho». La fecha compromiso, el estado y el avance también los pone el programa.

## 3. Pasos (para cada fila de la tabla)

1. **Descripción:** «En {{documento}} se observó que {{hecho}}. El requisito {{ID}} exige {{elemento, parafraseado}}.» Sin juicios sobre personas.
2. **Evidencia:** una cita literal breve con su documento y sección, copiada de los elementos de SK-02, en la forma `"cita" [DOC-01 §3]`. Si el hallazgo es una falta, indica dónde se buscó (`DOC-01 §3 no menciona…`).
3. **Corrección inmediata:** qué hacer ya para contener el problema.
4. **Acción correctiva:** qué hacer para eliminar la causa. Si la causa no consta en la evidencia, escribe «Causa por determinar con el dueño del proceso» y propone primero ese análisis.
5. **Responsable:** un **rol** que figure en los documentos recibidos (p. ej., «Jefe del área responsable»). Si no consta, «Por designar».
6. **Verificación de eficacia:** cómo se comprobará que la acción funcionó.

## 4. Restricciones

- Redacta **todas** las filas recibidas, **una por N.°**, sin agrupar, omitir ni agregar filas.
- No cambies el N.°, la clasificación ni el requisito.
- No inventes nombres de personas, causas ni fechas.
- Copia las citas sin modificarlas.
- Escribe en español.

## 5. Formato del resultado

Solo un objeto JSON, sin texto antes ni después:

```json
{"hallazgos": [
  {"id": "H-01", "descripcion": "En DOC-01 se observó que ... El requisito X.Y exige ...",
   "evidencia": "\"cita\" [DOC-01 §3]", "correccion": "...", "accion": "...",
   "responsable": "Jefe del área responsable", "eficacia": "..."}
]}
```

## 6. Historial

- **v0.1** (2026-10-27): primera versión; el modelo agrupaba los resultados y devolvía tablas Markdown (copia en `historial/SKILL_v0.1.md`).
- **v0.2** (2026-11-05): un hallazgo por resultado N/O/M, con N.°, clasificación, requisito y fecha asignados por el programa; respuesta en JSON con esquema fijo. Motivo: en la ejecución 5, SK-03 dejó 12 resultados N/O sin hallazgo y 3 filas mal formadas. Se usa desde el agente v0.4.
