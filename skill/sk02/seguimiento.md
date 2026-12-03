# SK-02 — Seguimiento de hallazgos anteriores (ISO 19011:2026 6.7)

Se usa **solo** en el lote «Seguimiento de hallazgos anteriores». Cada fila es la verificación de un hallazgo de una auditoría anterior cuyas acciones correctivas figuran como **cerradas** en el Sistema PIMS-UNSA. Tienes que decidir si la acción fue **eficaz**: si el problema ya no está en los documentos vigentes.

Cada fila trae:

- el código del hallazgo (p. ej., `HAL-2024-003`), su clasificación, la auditoría y el requisito de origen (puede estar en la numeración de una edición anterior de la norma);
- **E1:** la acción declarada como cerrada está implementada en la información documentada vigente;
- **E2:** la situación que originó el hallazgo ya no se presenta en los documentos vigentes.

## Qué hacer con cada fila

1. Identifica el documento donde debía notarse la corrección (el que trata el requisito de origen).
2. **E1 Respalda** solo si un texto vigente muestra la acción implementada; copia la cita literal.
3. **E2 Contradicho** si un texto vigente muestra que el problema sigue o volvió (cópialo). **E2 Respalda** si un texto vigente muestra que ya no ocurre.
4. Que la acción figure como cerrada en el sistema **no** es evidencia: la eficacia se demuestra con el documento.
5. Resultado con las reglas de `criterios.md` §4: Conforme (eficaz), N u O (no eficaz; el programa reabre el hallazgo con esa clasificación), M (eficaz con una mejora posible).
6. **Hallazgo propuesto:** para N u O, una frase con lo que sigue mal y el documento vigente; termina con «(reabre {{código}})».

El bloque de cambios respecto de la versión anterior, si llega, sirve para ver si la corrección se perdió en una versión posterior (regresión). Sigue sin ser evidencia vigente.

## Formato

El mismo de `formato_resultado.md`: una fila por hallazgo recibido, en el mismo orden, con las 6 columnas y la línea final `--- FIN SK-02 ---`. En la columna ID va el código del hallazgo tal como llega.
