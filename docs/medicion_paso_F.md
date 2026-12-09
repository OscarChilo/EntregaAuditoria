# Paso F — Medición final del agente de auditoría

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Auditoría AUD-2026-001 (ISO/IEC 27701:2025, cl. 9.2; ISO 19011:2026, cl. 6) sobre los 28 documentos SIM-PIMS vigentes y los registros de la BD-PIMS-UNSA.
> Fecha: 2026-12-09 · modelo `gemini-3.5-flash-lite` (nivel gratuito) · agente **v0.7.2**.

Detalle por ejecución, por vacío y por falso positivo:
- [medicion_paso_F_v0.7.2.md](medicion_paso_F_v0.7.2.md): ejecuciones 17–19, la medición final.
- [medicion_paso_F_v0.7.1.md](medicion_paso_F_v0.7.1.md): ejecuciones 14–16, para comparar.

Ambos se generan con `agente/medir_varias.py`.

## 1. Método

- **Clave:** `simulacion/clave/clave_simulacion.md` v1.6 contiene 17 vacíos sembrados (S-01 a S-17) y 5 hallazgos de 2025 con resultado de seguimiento esperado (`clave_historial_2019-2026.md` §3). El agente no lee la clave.
- **Repeticiones:** la salida del modelo varía mucho entre ejecuciones. Por eso cada versión se ejecutó **3 veces con la misma entrada**, y se reportan la media y el rango, no la mejor ejecución.
- **Qué cuenta como detectado:**
  - **Detectado:** la clasificación es la esperada o la aceptable (p. ej., «N (o O)»).
  - **Exacto:** la clasificación es la esperada.
  - **Posible falso positivo (FP):** una N u O en un requisito que la clave no tiene como vacío.
- **Medición por separado de:**
  - vacíos en documentos que no son regresión;
  - regresiones de la v3.1, que el bloque de comparación entre versiones facilita;
  - vacíos en registros, que detectan las pruebas RG sin IA.

## 2. Resultado

| Métrica | v0.7.0 (ejec. 10, 1 vez) | v0.7.1 (ejec. 14–16) | **v0.7.2 (ejec. 17–19)** |
|---|---|---|---|
| Vacíos detectados, de 17 | 11 | 11.0 (10–12) | **13.0 (12–14)** |
| Clasificación exacta, de 17 | 8 | 9.7 (8–11) | **11.7 (11–12)** |
| Posibles FP | 20 | 23.3 (19–27) | 26.0 (15–33) |
| Seguimiento correcto, de 5 | 3 | 4.0 | **4.0** |
| Reaperturas correctas, de 2 | — | — | **2.0** |
| Tokens de entrada por ejecución | — | ≈ 997 mil | ≈ 1 024 mil |

**Por tipo de vacío (v0.7.2):**

| Tipo de vacío | Detección |
|---|---|
| En registros, con pruebas RG (S-15, S-16) | **100 %** |
| En documentos, sin regresión | 81 % |
| En documentos, regresiones | 67 % |

**Vacíos detectados siempre (3 de 3):** S-04, S-05, S-07, S-08, S-09, S-11, S-12, S-13, S-15, S-16 y S-17.

**Vacíos detectados a veces:**
- S-01 y S-06: 2 de 3.
- S-02 y S-03: 1 de 3.

**Vacíos nunca detectados:**
- **S-10 (A.3.11):** sale «Conforme» en las 3 ejecuciones. El procedimiento de incidentes (SIM-PIMS-11) no asigna responsables a cada etapa, pero el modelo da por cumplidos los «roles y responsabilidades» porque el documento describe el proceso. Incluso la segunda pasada lo confirma.
- **S-14 (7.4):** sale «Conforme» en las 3. La matriz de comunicaciones (SIM-PIMS-17) omite a las instituciones en convenio para las que la UNSA es encargada. Detectarlo exige cruzarla con el alcance (SIM-PIMS-01), y el modelo solo valora que la matriz esté completa en su forma (qué, cuándo, a quién, cómo).

**Seguimiento (ISO 19011 6.7):**
- HAL-2025-001, -002, -003 y -E02 salen bien en las 3 ejecuciones.
- **HAL-2025-E01** sale NO EFICAZ en las 3, cuando la clave espera EFICAZ. El modelo se apoya en el historial de cambios y en el registro de no conformidades, aunque la skill le pide verificar en el documento operativo. Es un error del modelo y no una postura defendible.

**v0.7.2 frente a v0.7.1:**
- La medición final mejora en +2 vacíos detectados y +2 exactos.
- La v0.7.2 reconstruye las filas en las que el modelo escribe «|» dentro del texto. Antes, esas filas se leían corridas y su resultado se perdía.
- Los FP suben levemente y su rango es amplio (15–33). La diferencia de FP entre versiones queda dentro de la variación entre ejecuciones.

## 3. Revisión manual de los falsos positivos recurrentes

Son 13 los requisitos que salen N u O en las 3 ejecuciones sin ser un vacío de la clave. Se revisaron uno a uno:

| Tipo | Requisitos | Lectura del auditor |
|---|---|---|
| **Duplicado** de un vacío sembrado en un requisito vecino | 4.3, 7.5.3, 8.1 (S-07: control de documentos) · 8.3 (S-04: tratamiento de riesgos) | Un mismo problema se registra en dos requisitos. En el informe se pueden **agrupar**; no es un error de fondo. |
| **Plausible:** el conjunto de prueba no lo previó | A.1.3.5 (mecanismo para modificar o retirar el consentimiento) · A.2.4.3 · A.2.5.9 (aviso de cambio de subcontratistas) | Son observaciones defendibles que el equipo auditor puede aceptar. |
| **Fuera del alcance del conjunto** | A.3.7, A.3.9, A.3.23, A.3.26 (controles de seguridad 27001) · A.1.4.4 | El modelo pide a la declaración de aplicabilidad (SIM-PIMS-05) el detalle operativo de controles que no tienen documento propio en la simulación. Es un sobrealcance: la evidencia correcta sería la política de seguridad del SGSI, que la simulación no incluye. |
| **Contradicción** entre evidencia y resultado | A.3.17 y a veces 4.3 | La evidencia describe conformidad, pero el resultado es N u O. El revisor lo corrige de inmediato; queda como mejora pendiente del verificador. |

Conclusión: de los 13, ninguno es un hallazgo inventado sin base. Unos 4 son duplicados y 3 son plausibles. Los demás se explican por los límites del conjunto de prueba o por una incoherencia visible. Por eso los FP **no se pueden publicar sin revisión** (el agente propone y el equipo auditor revisa). Los FP que aparecen en una sola ejecución (16 en la v0.7.2) son ruido del modelo.

## 4. Limitaciones y sesgo

1. **Sesgo de construcción:** la misma IA redactó los documentos sintéticos, la clave y las skills. Las cifras miden la detección de vacíos sembrados, no la calidad de una auditoría real.
2. **Las pruebas RG** listan excepciones calculadas por reglas. Su 100 % mide que el modelo traslada la excepción al resultado, no que la descubra.
3. **Regresiones:** el bloque de cambios entre versiones señala qué texto desapareció, lo que las hace más fáciles de detectar. Aun así, se detectan menos (67 %) porque varias están en detalles.
4. **Variación:** entre ejecuciones con la misma entrada, los detectados varían en ±1 y los FP entre 15 y 33. Por eso una sola ejecución no basta para comparar versiones.
5. **Un solo modelo:** todo se midió con `gemini-3.5-flash-lite` (nivel gratuito). Con modelos mayores hubo un error 503 por saturación de Google (ejecución 10 del paso E). La medición con el modelo final queda **pendiente**.
6. **Costo:** cada ejecución hace unas 17 llamadas y usa ≈ 1 millón de tokens de entrada reales, con un tope de 150 000 estimados por minuto. Tarda entre 5 y 7 minutos.

## 5. Pendientes para una versión futura

- S-10 y S-14: el modelo no los ve. Para S-14 hace falta cruzar dos documentos, y eso se puede hacer **sin IA**: las partes interesadas del alcance contra la matriz de comunicaciones. Para S-10 se puede agregar una pregunta dirigida en la lista de verificación: «¿cada etapa tiene un responsable?».
- HAL-2025-E01: el modelo sigue citando el historial de cambios. Se podría excluir el historial del bloque de seguimiento y no solo marcar la cita como débil.
- Contradicción entre evidencia y resultado: una regla del verificador que detecte una evidencia afirmativa con resultado N u O.
- Agrupar en el informe los duplicados de requisitos vecinos.
- Repetir la medición con el modelo final cuando haya disponibilidad.

## 6. Cómo reproducir

```powershell
# 3 ejecuciones reales (requiere GEMINI_API_KEY)
.venv\Scripts\python.exe -m agente.auditar simulacion\plan_AUD-2026-001.json simulacion\documentos
# medir cada una y consolidar
.venv\Scripts\python.exe -X utf8 -m agente.medir resultados_agente\ejecucionNN_*
.venv\Scripts\python.exe -X utf8 -m agente.medir_varias resultados_agente\ejecucion17_* resultados_agente\ejecucion18_* resultados_agente\ejecucion19_* --salida docs\medicion_paso_F_v0.7.2.md
```
