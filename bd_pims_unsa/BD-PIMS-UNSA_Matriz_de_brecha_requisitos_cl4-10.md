# BD-PIMS-UNSA — Matriz de brecha SGSI/PIMS: requisitos de las cl. 4–10 (69 comunes + 17 propios de ISO/IEC 27701:2025)

> **Para qué sirve:** completar la matriz de brecha del Sistema PIMS-UNSA (`core_gaprequirement`) para que el Agente de Auditoría pueda importar a su lista de verificación los requisitos de **privacidad**, y no solo los del SGSI.
> **Fuente:** ISO/IEC 27701:2025, cl. 4–10 (`InformeInformacion/NORMA_ISO-IEC-27701-2025/ISO-IEC-27701-2025_PIMS_ES_Parte1_pag01-20_Clausulas_0-11.md`). Las descripciones son **paráfrasis**, no texto literal de la norma.
> **Estado:** propuesta del 2026-12-02, pendiente de aprobación del equipo. **Ya está cargada** en `BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql` (86 filas), que la genera desde `BD-PIMS-UNSA_semilla_core_gaprequirement_requisitos_P.csv`.

## 1. Por qué se agregan filas en lugar de reemplazar las 69

El esquema de referencia (GESTITEL) trae 69 requisitos de las cl. 4–10 de **ISO/IEC 27001:2022**, redactados para el SGSI. Las cl. 4–10 de ISO/IEC 27701:2025 siguen la **misma estructura armonizada**: la mayoría de los requisitos son iguales y solo cambia «SGSI» por «PIMS». La diferencia está en unos pocos requisitos propios de la privacidad.

| Opción | Ventaja | Desventaja | Decisión |
|---|---|---|---|
| A. Reescribir las 69 filas para el PIMS | Una sola matriz «pura» de privacidad | Se pierde la parte de 27001, que la consigna pide integrar; se modifican los datos semilla heredados de GESTITEL | No |
| B. Dejar las 69 sin cambios | Ningún trabajo | El agente auditaría solo con criterios del SGSI y **no vería** el rol, los titulares ni los riesgos para los titulares | No |
| **C. Mantener las 69 como base común redactada «SGSI/PIMS» + agregar 17 filas `P-`** | Respeta el modo integrado del Sistema PIMS-UNSA (`ISO27001_27701_INT`); la auditoría combinada cubre las dos normas; los códigos de las 69 no cambian | Hay que leer cada fila `P-` junto a la fila común que complementa | **Aplicada** en la BD-PIMS-UNSA |

**Cómo se leen juntas:** en la BD-PIMS-UNSA las 69 filas comunes ya dicen «SGSI/PIMS» (p. ej., «propósito del SGSI/PIMS»), y la fila 5.3.b dice «Responsable de seguridad de la información designado (OTI)». Por ejemplo, la fila 5.2.a (política de SI) se audita junto con P-5.2.a (política de privacidad). Las 69 + 17 = **86 requisitos** forman el criterio de cl. 4–10 de la auditoría combinada (ISO 19011: auditoría combinada; matriz de integración §2).

**Restricciones del esquema de la BD-PIMS-UNSA que se respetaron:**
- `requirement_code` es único y admite hasta 10 caracteres; el prefijo `P-` evita choques con «4.1», «5.2.a», etc.;
- `soa_clause` solo admite 4 a 10;
- `current_level` / `target_level` vacíos significan «Sin evaluar»;
- `status = P` (pendiente).

## 2. Filas que se agregan (17)

| `requirement_code` | `soa_clause` | `standard` (título) | `description` (paráfrasis) | Complementa la fila SGSI | `priority` | Equivalente 27701:2019 {{por verificar}} |
|---|---|---|---|---|---|---|
| P-4.1.a | 4 | Rol en el tratamiento de IIP | Determinar si la organización actúa como responsable (incluido corresponsable) o como encargado del tratamiento de IIP, en cada tratamiento. | 4.1 | A | 5.2.1 |
| P-4.1.b | 4 | Roles separados responsable / encargado | Si la organización actúa en ambos roles, definir roles separados, cada uno con su propio conjunto de controles (Tablas A.1 y A.2). | 4.1 | A | 5.2.1 |
| P-4.1.c | 4 | Cambio climático como cuestión del contexto | Determinar si el cambio climático es una cuestión pertinente para el PIMS. | 4.1 | B | — (nuevo) |
| P-4.2.a | 4 | Titulares de IIP como partes interesadas | Incluir entre las partes interesadas a quienes tienen intereses o responsabilidades en el tratamiento de IIP, entre ellos los titulares de IIP. | 4.2.a | A | 5.2.2 |
| P-4.3.a | 4 | Tratamiento de IIP dentro del alcance | El alcance del PIMS debe incluir el tratamiento de IIP. | 4.3.a | A | 5.2.3 |
| P-5.2.a | 5 | Política de privacidad | Establecer una política de privacidad apropiada al propósito de la organización, que dé el marco para los objetivos e incluya los compromisos de cumplir los requisitos aplicables y de mejora continua. | 5.2.a | A | 5.3.2 |
| P-5.3.b | 5 | Responsable del PIMS designado | Asignar la responsabilidad y autoridad de asegurar la conformidad del PIMS con la norma e informar de su desempeño a la alta dirección (en la UNSA: responsable u oficial de datos personales). | 5.3.b | A | 5.3.3 |
| P-6.1.2.b | 6 | Evaluaciones de riesgo comparables | Asegurar que las evaluaciones de riesgos de privacidad repetidas den resultados coherentes, válidos y comparables. | 6.1.2.a | M | 5.4.1.2 |
| P-6.1.2.c | 6 | Riesgos de privacidad y sus propietarios | Identificar los riesgos de protección de la privacidad y de seguridad de la información dentro del alcance, con sus propietarios. | 6.1.2.b | A | 5.4.1.2 |
| P-6.1.2.d | 6 | Consecuencias para los titulares de IIP | Al analizar los riesgos, evaluar las consecuencias tanto para la organización como para los titulares de IIP. | 6.1.2.c | A | 5.4.1.2 |
| P-6.1.3.a | 6 | Tratamiento de riesgos para los titulares | El tratamiento de riesgos debe cubrir los riesgos del tratamiento de IIP, incluidos los riesgos para los titulares y la seguridad de la IIP. | 6.1.3.a | A | 5.4.1.3 |
| P-6.1.3.c | 6 | Programa de seguridad de la información | Identificar y documentar el programa de seguridad de la información de la organización con sus controles (6.1.3 c recomienda 15 temas mínimos). | 6.1.3.b | A | — (nuevo; en 2019 lo cubría el SGSI) |
| P-6.1.3.d | 6 | Comparación con el Anexo A de ISO/IEC 27701 | Comparar los controles determinados con el Anexo A (A.1, A.2, A.3) para verificar que no se omitió ninguno necesario. | 6.1.3.c | A | 5.4.1.3 |
| P-6.1.3.e | 6 | Declaración de aplicabilidad del PIMS | Elaborar la DdA con los controles necesarios, la justificación de su inclusión, si están implementados y la justificación de las exclusiones, incluidas las debidas a requisitos legales. | 6.1.3.d | A | 5.4.1.3 |
| P-6.1.3.h | 6 | Orientación del Anexo B | Considerar la orientación del Anexo B al implementar los controles. | 6.1.3.e | M | — |
| P-6.2.a | 6 | Objetivos de privacidad | Establecer objetivos de privacidad coherentes con la política, que consideren los requisitos aplicables, se comuniquen, se actualicen y estén documentados. | 6.2.a | A | 5.4.2 |
| P-9.1.a | 9 | Desempeño en privacidad | Evaluar el desempeño en privacidad y la eficacia del PIMS. | 9.1.c | A | 5.7.1 |

**Notas:**
- **Equivalente 2019:** ISO/IEC 27701:2019 no tenía cl. 4–10 propias, sino que extendía las de 27001 en su cláusula 5. La columna indica el apartado de 2019 que, según el equipo, añadía ese requisito. El Anexo F de 2025 solo trae la correspondencia de los controles, no la de las cláusulas, así que **debe verificarse con el PDF de 2019**.
- **P-4.1.c** (cambio climático) también figura en la enmienda de 2024 de las normas de sistemas de gestión {{por verificar}}. Se incluye porque el texto de 27701:2025 la exige.
- **Requisitos que no generan fila nueva** porque son idénticos a la fila común (cambiando SGSI por PIMS): 4.4; 5.1; 6.1.1; 6.1.3 f–g; 6.3; 7.1–7.5; 8.1–8.3; 9.2; 9.3; 10.1; 10.2.
- **Lo legal** (Ley N.° 29733) no va en esta matriz. Está en los controles: `core_annexacontrol.law_29733_articles`.

## 3. Uso en la simulación 2019–2026

| Periodo | Filas que audita el agente | Criterio |
|---|---|---|
| 2019–2024 | 69 comunes + filas `P-` leídas con la numeración de 2019 (columna «Equivalente 2019») | ISO/IEC 27701:2019 como extensión de 27001 |
| 2025 (transición) | 86 | ISO/IEC 27701:2019 → 2025 |
| 2026 | 86 | ISO/IEC 27701:2025 |

En `core_auditchecklistitem`, el ítem importado conserva el código en `source_requirement_code` (p. ej., `P-6.1.2.d`) y la edición en `standard` (ver `BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`, C2).
