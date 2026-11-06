# SK-02 — Segunda pasada (revisión de filas observadas)

Se usa **solo** cuando el programa del agente devuelve filas de una primera evaluación que el verificador automático observó. Cada fila llega con:

- el requisito y sus elementos;
- tu respuesta anterior (elementos y resultado);
- la **observación del verificador**: qué cita no aparece literalmente en el documento indicado, o por qué el resultado no es coherente con los elementos.

## Qué hacer con cada fila

1. Vuelve a buscar en los documentos un texto que trate **exactamente** cada elemento observado (prueba de pertinencia, `criterios.md` §2).
2. Si lo encuentras, cópialo **literalmente**, sin unir frases de lugares distintos ni completar palabras, con su documento y sección.
3. Si **no** existe un texto literal que lo respalde, el elemento queda en **Falta**, indicando el documento donde debía estar si corresponde (`E2 Falta [CÓDIGO §sección]`).
4. Recalcula el resultado con las reglas de `criterios.md` §4. No mantengas un resultado favorable sin evidencia literal. Si ningún documento aporta evidencia de ningún elemento y la norma no exige información documentada para el requisito, el resultado es «Sin evidencia», no N.
5. Revisa también los elementos que **no** fueron observados: deben seguir respaldados con citas literales.

## Formato

El mismo de `formato_resultado.md`: una fila por requisito recibido, en el mismo orden, con las 6 columnas, y la línea final `--- FIN SK-02 ---`. No agregues requisitos que no llegaron.
