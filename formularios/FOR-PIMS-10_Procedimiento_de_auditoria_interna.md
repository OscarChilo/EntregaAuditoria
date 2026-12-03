# Procedimiento de auditoría interna del PIMS

> **Formulario adaptado** de `10_Procedimiento_para_Auditoria_interna/Procedimiento_para_auditoria_interna_ES.docx` (ISO 27001:2013)
> a **ISO/IEC 27701:2025, cl. 9.2** y a las directrices de **ISO 19011:2026** (cl. 5 programa, cl. 6 auditoría, cl. 7 competencia).
> Plantilla sin poblar: los campos `{{…}}` se completan en la etapa de datos sintéticos.

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-10 |
| Versión | {{versión}} |
| Fecha de la versión | {{AAAA-MM-DD}} |
| Elaborado por | {{rol: Jefe de la Oficina de Protección de Datos Personales (OPDP)}} |
| Revisado por | {{rol: Comité de Privacidad y Seguridad de la Información (CPSI)}} |
| Aprobado por | {{rol: Rectorado — resolución N.° …}} |
| Nivel de confidencialidad | Uso interno |

## Historial de modificaciones

| Fecha | Versión | Elaborado por | Descripción de la modificación |
|---|---|---|---|
| {{2019-MM-DD}} | 1.0 | {{}} | Versión inicial: PIMS como extensión del SGSI (ISO/IEC 27701:2019 sobre ISO/IEC 27001:2013); auditoría según ISO 19011:2018 |
| {{2022-MM-DD}} | 2.0 | {{}} | Transición del SGSI a ISO/IEC 27001:2022; lista de verificación de seguridad actualizada |
| {{2025-MM-DD}} | 3.0 | {{}} | PIMS independiente según ISO/IEC 27701:2025 (Anexo A: tablas A.1, A.2 y A.3) |
| {{2026-MM-DD}} | 3.1 | {{}} | Directrices de ISO 19011:2026; uso del Agente de Auditoría con IA y su supervisión humana |

## 1. Objetivo, alcance y usuarios

**Objetivo:** describir cómo se planifica, realiza, informa y da seguimiento a las auditorías internas del Sistema de Gestión de la Información de Privacidad (PIMS) de la Universidad Nacional de San Agustín de Arequipa (UNSA). Comprende el programa de auditoría, el plan de cada auditoría, la designación de auditores, la recolección de evidencias, los hallazgos, el informe y el seguimiento.

**Alcance:** todas las actividades y procesos incluidos en el alcance del PIMS (FOR-PIMS-03), tanto los tratamientos en los que la UNSA actúa como **responsable** del tratamiento (Tabla A.1) como aquellos en los que actúa como **encargado** (Tabla A.2), y los controles de seguridad del tratamiento (Tabla A.3).

**Usuarios:** alta dirección, CPSI, responsable del programa de auditoría, auditores internos, dueños de proceso auditados y el equipo que opera el Agente de Auditoría.

## 2. Documentos de referencia

- ISO/IEC 27701:2025, cláusula 9.2 (auditoría interna) y cláusula 10.2 (no conformidad y acción correctiva).
- ISO 19011:2026, Directrices para la auditoría de sistemas de gestión (ISO 19011:2018 para las auditorías anteriores a {{2026}}).
- ISO/IEC 27001:2022, cláusula 9.2, cuando la auditoría se combina con el SGSI.
- ISO/IEC 42001:2023, en lo aplicable al uso del Agente de Auditoría como sistema de IA (ver §9).
- Ley N.° 29733, Ley de Protección de Datos Personales, y su reglamento vigente (FOR-PIMS-02).
- Política de privacidad de la información (SIM-PIMS-02), alcance del PIMS (FOR-PIMS-03), declaración de aplicabilidad (FOR-PIMS-06).
- Procedimiento de no conformidades y acciones correctivas ({{código}}; lo gestiona el Agente de Acciones Correctivas).

## 3. Términos

| Término | Significado en este procedimiento (ISO 19011, cl. 3) |
|---|---|
| Programa de auditoría | Conjunto de auditorías planificadas para un periodo (aquí: plurianual 2019–2026 y su desglose anual) |
| Plan de auditoría | Descripción de las actividades y los arreglos de **una** auditoría |
| Criterios de auditoría | Requisitos contra los que se compara la evidencia (norma, ley, documentos internos) |
| Evidencia de auditoría | Registros, declaraciones o información verificables y pertinentes a los criterios |
| Hallazgo | Resultado de evaluar la evidencia contra los criterios: **N** no conformidad · **O** observación · **M** oportunidad de mejora (clasificación del Sistema PIMS-UNSA) |
| Conclusión de auditoría | Resultado de la auditoría, tras considerar los objetivos y todos los hallazgos |
| Seguimiento | Verificación de que las correcciones y acciones correctivas se completaron y son eficaces |

## 4. Programa de auditoría (ISO/IEC 27701 9.2.2 · ISO 19011 cl. 5)

### 4.1 Responsabilidad

El **{{rol: Jefe de la OPDP}}** gestiona el programa de auditoría. El **CPSI** lo aprueba y la alta dirección asigna los recursos.

### 4.2 Contenido mínimo

El programa de auditoría (Apéndice 1, FOR-PIMS-10-A1) define:

1. **Objetivos del programa** (19011 5.2), alineados con los objetivos de privacidad (6.2).
2. **Frecuencia:** al menos **una auditoría interna completa por año**, que cubra en forma acumulada todo el alcance del PIMS. Se programa antes de la revisión por la dirección (9.3).
3. **Priorización basada en riesgos** (27701 9.2.2; 19011 5.3). Se consideran:
   - la importancia de los procesos;
   - los riesgos de privacidad altos (insumo del Agente de Riesgos);
   - los incidentes del periodo (insumo del Agente de Incidentes);
   - los resultados de auditorías previas y las no conformidades abiertas;
   - los cambios normativos u organizacionales.
4. **Métodos:**
   - revisión documental;
   - entrevistas;
   - observación;
   - muestreo de registros (19011, Anexo A.6);
   - análisis asistido por el Agente de Auditoría.
5. **Responsabilidades, recursos y requisitos de informe.**
6. **Registro de ejecución:** fechas reales y estado (P planificada · R en curso · C cerrada).

### 4.3 Seguimiento y mejora del programa (19011 5.6 y 5.7)

Al cerrar cada año, el responsable del programa revisa:

- si se cumplió el programa;
- la eficacia de las auditorías (hallazgos confirmados frente a descartados);
- la competencia del equipo;
- los cambios necesarios para el año siguiente.

El resultado se informa en la revisión por la dirección (FOR-PIMS-11).

## 5. Designación de auditores (27701 9.2.2 b · 19011 5.5.4 y cl. 7)

1. El {{rol: Jefe de la OPDP}} propone y el CPSI designa al **auditor líder** y al equipo auditor de cada auditoría.
2. **Objetividad e imparcialidad:** ningún auditor audita su propio trabajo ni un proceso del que sea dueño o en el que haya trabajado durante los últimos {{12}} meses. La OPDP no audita sus propios procesos (registro de tratamientos, ARCO-P); esos procesos los audita un auditor de otra unidad o uno externo.
3. **Competencia mínima** (19011 7.2.3). Se evalúa con el método de 19011 7.4 y se registra en el plan de capacitación, que gestiona el Agente de Capacitación.

| Competencia | Auditor | Auditor líder |
|---|---|---|
| ISO/IEC 27701:2025 (cláusulas 4–10 y Anexo A) | Conocimiento | Dominio |
| Ley N.° 29733 y su reglamento | Conocimiento | Dominio |
| Técnicas de auditoría (ISO 19011) | Curso de auditor interno | Curso + ≥ {{2}} auditorías como auditor |
| Procesos universitarios auditados | Conocimiento general | Conocimiento general |
| Uso supervisado del Agente de Auditoría (§9) | Capacitación interna | Capacitación interna |

## 6. Realización de cada auditoría (19011 cl. 6)

| Paso | Actividad | Responsable | Registro |
|---|---|---|---|
| 6.1 | **Inicio:** contacto con los dueños de proceso, confirmación del alcance y solicitud de documentos (19011 6.2) | Auditor líder | Correo / acta |
| 6.2 | **Revisión de la información documentada** y del estado de los hallazgos anteriores (19011 6.3.1) | Equipo auditor + Agente de Auditoría | Lista de verificación (A3) |
| 6.3 | **Plan de la auditoría:** objetivos, alcance, criterios, ubicaciones, fechas, métodos, roles y recursos (19011 6.3.2.2) | Auditor líder | Plan (FOR-PIMS-10-A2) |
| 6.4 | **Reunión de apertura** (19011 6.4.3) | Auditor líder | Acta / lista de asistencia |
| 6.5 | **Recolección y verificación de evidencias:** entrevistas, observación, muestreo; el agente propone resultados con cita y página (19011 6.4.7) | Equipo auditor | Lista de verificación con evidencia |
| 6.6 | **Hallazgos:** clasificación N / O / M; las no conformidades se revisan con el auditado para confirmar la evidencia (19011 6.4.8) | Equipo auditor | Hallazgos |
| 6.7 | **Conclusiones y reunión de cierre** (19011 6.4.9 y 6.4.10) | Auditor líder | Acta de cierre |
| 6.8 | **Informe** (19011 6.5.1) dirigido al CPSI y a la alta dirección (27701 9.2.2 c) | Auditor líder | Informe (FOR-PIMS-10-A4) |
| 6.9 | **Plan de acción:** el auditado propone correcciones y acciones correctivas por cada N, con responsable y fecha (27701 10.2) | Dueño de proceso | Plan de acción (PIMS-UNSA) |
| 6.10 | **Seguimiento:** se verifica el cierre y la eficacia, como parte de la auditoría siguiente si corresponde (19011 6.7) | Auditor líder del periodo siguiente | Seguimiento (FOR-PIMS-10-A5) |

### 6.1 Criterios de clasificación de hallazgos

| Clase | Cuándo se usa | Requiere plan de acción |
|---|---|---|
| **N** No conformidad | Incumplimiento de un requisito («debe») de la 27701:2025, de la ley o de un documento interno del PIMS, con evidencia objetiva | Sí: corrección + análisis de causa + acción correctiva (10.2) |
| **O** Observación | Cumplimiento débil o riesgo de incumplir si no se actúa; evidencia incompleta | Recomendado |
| **M** Oportunidad de mejora | Cumple, pero puede hacerse mejor (incluye recomendaciones «debería» del Anexo B) | Opcional |

La ausencia de una recomendación («debería») **no** es una no conformidad.

## 7. Informe y comunicación

- El informe sigue el Apéndice 4 e incluye la declaración de que la auditoría es un ejercicio de muestreo (19011 6.5.1 k).
- No se incluyen en el informe no conformidades que no se presentaron al auditado durante la auditoría o en la reunión de cierre (19011 6.5.1).
- Las no conformidades se envían al **Agente de Acciones Correctivas** y las métricas de la auditoría al **Agente de Indicadores**.

## 8. Gestión de registros generados por este procedimiento

| Registro | Ubicación | Responsable | Protección | Conservación |
|---|---|---|---|---|
| Programa de auditoría (A1) | Sistema PIMS-UNSA — Gestión Documental | Jefe de la OPDP | Solo la OPDP edita; resto, lectura | {{8}} años (cubre el periodo 2019–2026) |
| Plan de auditoría (A2) | Sistema PIMS-UNSA — módulo Auditorías (`core_audit`) | Auditor líder | Lectura tras su aprobación | {{8}} años |
| Lista de verificación con evidencias (A3) | Sistema PIMS-UNSA — `core_auditchecklistitem` | Auditor líder | Solo lectura tras el cierre | {{8}} años |
| Hallazgos y planes de acción | Sistema PIMS-UNSA — `core_auditfinding`, `core_auditactionplan` | Auditor líder / dueño de proceso | Historial de cambios | Hasta {{3}} años después del cierre de la acción |
| Informe de auditoría (A4) | Sistema PIMS-UNSA — Gestión Documental | Auditor líder | PDF de solo lectura | {{8}} años |
| Seguimiento de hallazgos (A5) | Sistema PIMS-UNSA — Gestión Documental | Jefe de la OPDP | Solo la OPDP edita | {{8}} años |
| Ejecuciones del Agente de Auditoría (enviado, respuestas, verificación) | `resultados_agente/` | Equipo auditor | Sin datos personales reales | Mientras dure la auditoría + {{1}} año |

Solo el Jefe de la OPDP puede conceder acceso a estos registros a otras personas.

**Cómo se llenan los registros en el Sistema PIMS-UNSA:** según `bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`.
- C1: el programa = filas de `core_audit`; auditoría interna anual `AUD-AAAA-001` y externa trienal `AUD-AAAA-002`.
- C2–C3: criterios y resultado de cada ítem.
- C4–C5: código `HAL-AAAA-NNN` y seguimiento entre años.
- C8: sin datos personales en los textos.

## 9. Uso del Agente de Auditoría con IA (ISO/IEC 42001:2023, en lo aplicable)

El Agente de Auditoría es una **herramienta de apoyo** del equipo auditor. No es auditor ni firma conclusiones.

| Regla | Referencia ISO/IEC 42001 (Anexo A) |
|---|---|
| Uso previsto: proponer la lista de verificación, los resultados con cita, los hallazgos, los planes de acción y el borrador de conclusiones. Todo lo revisa el equipo auditor. | A.9.4 Uso previsto del sistema de IA |
| Revisión humana obligatoria en tres puntos de control: aprobación del plan, revisión de los resultados de SK-02 y revisión antes de cargar en el Sistema PIMS-UNSA | A.9.2 Procesos para el uso responsable |
| Se conservan lo enviado, las respuestas originales y las verificaciones automáticas de cada ejecución | A.6.2.8 Registro de eventos |
| Solo se envían documentos públicos o sintéticos; los nombres de personas se ocultan | A.7.4 Calidad de los datos · ISO/IEC 27701 A.1.4.2 Limitar la recogida |
| La precisión se mide con un conjunto de prueba (vacíos sembrados) y los resultados se informan | A.6.2.4 Verificación y validación |
| Roles: quién opera el agente, quién revisa y quién aprueba | A.3.2 Roles y responsabilidades de IA |

## 10. Validez y gestión del documento

Este documento es válido desde {{fecha}}. Su propietario es el {{rol: Jefe de la OPDP}}, que lo revisa al menos una vez al año.

Criterios para evaluar la eficacia de este procedimiento:

- porcentaje del programa anual ejecutado en la fecha prevista;
- porcentaje de no conformidades cerradas y eficaces en el plazo acordado;
- número de hallazgos detectados por auditorías externas que no se detectaron en la auditoría interna previa;
- porcentaje de propuestas del Agente de Auditoría confirmadas por el equipo auditor (precisión del agente).

## 11. Apéndices

| Apéndice | Archivo | Origen |
|---|---|---|
| A1 Programa de auditoría (plurianual y anual) | `FOR-PIMS-10-A1_Programa_de_auditoria_plurianual_2019-2026.md` | Adapta el Apéndice 1 original |
| A2 Plan de auditoría | `FOR-PIMS-10-A2_Plan_de_auditoria.md` | **Nuevo** (19011 6.3.2; campos de `core_audit`) |
| A3 Lista de verificación | `FOR-PIMS-10-A3_Lista_de_verificacion.md` | Adapta el Apéndice 3 original |
| A4 Informe de auditoría | `FOR-PIMS-10-A4_Informe_de_auditoria.md` | Adapta el Apéndice 2 original |
| A5 Seguimiento de hallazgos | `FOR-PIMS-10-A5_Seguimiento_de_hallazgos_entre_auditorias.md` | **Nuevo** (19011 6.7; seguimiento entre años) |

{{cargo}} · {{nombre}} · {{firma}}
