# SK-02 — Criterios de evaluación de evidencias

Metodología del equipo. Los requisitos vienen de ISO/IEC 27701:2025; la forma de decidir el resultado es nuestra.

## 1. Qué cuenta como evidencia

- Un texto de un documento entregado que trata **el mismo elemento** del requisito.
- Un encabezado o metadato del documento (fecha, versión, estado, aprobación) también es evidencia sobre ese documento.
- Una tabla es evidencia de lo que dice cada celda, fila por fila.
- Una prueba sobre registros (`<<<REGISTRO RG-NN>>>`, §8) es evidencia de **operación**: muestra lo que los registros contienen, no lo que los documentos dicen.

## 2. Prueba de pertinencia

Antes de usar una cita, pregúntate: ¿este texto trata **exactamente** el elemento, o solo un tema vecino?

- «Se hacen copias de seguridad» no es lo mismo que «se prueban las restauraciones».
- «Existe un formulario de quejas» no es lo mismo que «las quejas se responden en un plazo definido».
- «Se elaboró un inventario» no es lo mismo que «el inventario se mantiene actualizado».
- Una intención futura («se programó», «se considerará») no demuestra que algo se hizo.
- Un anuncio («este documento describe…») no es el contenido. Tampoco lo es el **propósito** del documento («Establecer cómo…»).
- Un **encabezado de tabla** o un **título de sección** (p. ej., «Proveedor | Servicio | Fecha de renovación» o «Mantenimiento de equipos») no demuestra nada: la evidencia está en las filas. Si el elemento es una columna de una tabla, revisa **todas** las filas: una celda con «—» o vacía en una fila que debía tenerla deja el elemento incompleto (O) o, si es la única fila, en Falta.
- El **historial de cambios** y el registro de acciones **declaran** que algo se hizo; la evidencia es el texto vigente donde se nota el cambio.
- Revisa también el **encabezado** del documento (versión, estado, aprobación): un documento en borrador o pendiente de aprobación no demuestra que el contenido esté aprobado.
- Una cita de una o dos palabras sin su fila (p. ej., «Semestral») no basta: copia la fila completa con sus celdas separadas por « · ».

Si la cita no pasa la prueba, el elemento queda como **Falta**.

## 3. Estado de cada elemento

| Estado | Cuándo | Formato |
|---|---|---|
| **Respalda** | Un texto pertinente lo demuestra | `E1 Respalda ← "cita literal" [CÓDIGO §sección]` |
| **Falta** | No hay texto pertinente. Si buscaste en el lugar esperable, indícalo | `E2 Falta [CÓDIGO §sección]` o, si ningún documento trata el requisito, `E2 Falta` |
| **Contradicho** | Un texto dice lo contrario o deja el elemento sin efecto | `E3 Contradicho ← "cita literal" [CÓDIGO §sección]` |

Los elementos marcados **[recomendación]** («should» en la norma) nunca producen una N.

## 4. Resultado del requisito

| Resultado | Regla |
|---|---|
| **Conforme** | Todos los elementos están en **Respalda** (los [recomendación] pueden faltar) |
| **N — No conformidad** | Al menos un elemento obligatorio está en **Contradicho**, o en **Falta** con lugar esperable indicado (el documento que debía contenerlo existe y no lo contiene) |
| **O — Observación** | Todos los elementos tienen algo de evidencia, pero al menos uno es débil, incompleto o parcial (p. ej., la tabla tiene el dato en unas filas y no en otras), o hay un riesgo concreto de incumplir |
| **M — Oportunidad de mejora** | El requisito es conforme, pero hay una mejora clara, o falta solo un elemento [recomendación] |
| **Sin evidencia** | Ningún documento entregado aporta evidencia de ningún elemento del requisito (todos en **Falta**, ninguno en Respalda ni Contradicho) y la norma **no** exige información documentada para él. No es un hallazgo: se pide evidencia |

Reglas adicionales:

- **Una falta en el lugar esperable es N, no «Sin evidencia».** Ejemplo: el documento que trata el requisito existe y omite un elemento que el requisito exige → N.
- **Silencio total no es no conformidad.** Si ningún documento aporta evidencia de ningún elemento, el resultado es «Sin evidencia», salvo que la norma exija información documentada para ese requisito (columna «Información documentada exigida»): en ese caso la ausencia del documento es N.
- **Una cita debe ser textual.** No unas frases de lugares distintos ni completes palabras; si no hay un texto que respalde el elemento, márcalo como Falta.
- **Entre N y O, decide por el elemento:** si el elemento obligatorio no aparece en absoluto → N; si aparece de forma incompleta → O.
- **Contradicción entre documentos:** si dos documentos dicen cosas incompatibles sobre el mismo elemento, cita ambos y marca **O** (salvo que uno de ellos sea claramente el vigente).
- **No compenses:** un elemento respaldado no cubre a otro que falta.

## 5. Evidencia encontrada (columna para el Sistema PIMS-UNSA)

- Una o dos frases, en tercera persona, con el código de los documentos: «DOC-01 §3 define el procedimiento y sus responsables; no indica la frecuencia de revisión.»
- No repitas las citas completas: ya están en la columna de elementos.

## 6. Hallazgo propuesto

- Solo para N, O o M. Para Conforme o Sin evidencia, escribe «—».
- Una frase: «{{documento}}: {{qué falta o qué está mal}} ({{ID}} {{elemento}}).»

## 7. Cambios respecto de la versión anterior (regresiones)

Algunas auditorías traen un bloque `<<<CAMBIOS RESPECTO DE LA VERSIÓN ANTERIOR>>>` con el texto que la versión anterior de cada documento tenía y la vigente eliminó o cambió.

- Ese texto **no es evidencia vigente**: no lo cites como «Respalda» ni como «Contradicho». Las citas salen solo de los documentos vigentes.
- Úsalo para reconocer **regresiones**: si un elemento está en **Falta** o **Contradicho** y la versión anterior sí lo trataba, termina el hallazgo propuesto con «(regresión: la v{{versión anterior}} lo incluía)».
- Un cambio no es un hallazgo por sí mismo: solo importa si deja sin cubrir un elemento del requisito.

## 8. Pruebas sobre registros (evidencia de operación)

Algunas auditorías traen bloques `<<<REGISTRO RG-NN>>>`: consultas a la base de datos del PIMS preparadas sin IA sobre la población completa de un registro (consentimientos, evaluaciones de impacto, solicitudes de los titulares, transferencias, inventario). Traen la consulta aplicada, la población, el resultado y las excepciones.

- Son evidencia como un documento: cítalas con su código y texto literal, p. ej., `[RG-01] "C-005"`.
- Los conteos, plazos y excepciones **ya están calculados**: úsalos tal como vienen; no los recalcules ni los completes.
- Un documento describe el diseño (qué debe hacerse); la prueba muestra la operación (qué se hizo). Si el documento respalda un elemento y la prueba muestra excepciones sobre ese mismo elemento, el elemento queda **Contradicho** por esas excepciones (cítalas).
- «Sin excepciones en la población revisada» respalda la operación del elemento que la consulta comprueba, y nada más.
- Una excepción que coincide con una situación conocida y en curso que los documentos ya tratan (p. ej., un hallazgo anterior con acción en plazo) se menciona en la evidencia; el hallazgo propuesto lo dice expresamente.

