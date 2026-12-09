# bd_pims_unsa — Base de datos del PIMS de la UNSA (BD-PIMS-UNSA)

Los agentes del PIMS trabajan sobre los documentos **y** sobre los registros de la base de datos del **Sistema PIMS-UNSA**. Esta carpeta contiene esa base de datos, adaptada a la UNSA a partir del esquema de referencia de GESTITEL, y las reglas con que el Agente de Auditoría la llena.

| Archivo | Contenido | Estado |
|---|---|---|
| `BD-PIMS-UNSA_Modelo_de_datos.md` | **Empezar aquí.** Nombres del proyecto, qué se adaptó, tablas por módulo con su nombre lógico, el agente y la unidad de la UNSA responsable | v1.0 (2026-12-02) |
| `BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql` | Base de datos de la UNSA: esquema `pims_unsa` y semillas adaptadas (86 requisitos, 142 controles, catálogos). **Generado: no editar a mano.** | Probado: carga sin errores en PostgreSQL 16 (Docker, 2026-12-02), sin las 2 líneas `\restrict` propias de psql 18 |
| `generar_BD-PIMS-UNSA_desde_referencia.py` | Script que genera el `.sql` anterior desde el volcado de referencia | Reproducible |
| `BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md` | C1–C8: cómo se llenan las tablas de auditoría para cubrir lo que el esquema no tiene | Propuesta v1.0 |
| `BD-PIMS-UNSA_Matriz_de_brecha_requisitos_cl4-10.md` | Por qué la matriz de brecha tiene 69 requisitos SGSI/PIMS + 17 propios de 27701 | Propuesta (falta el visto bueno del equipo) |
| `BD-PIMS-UNSA_semilla_core_gaprequirement_requisitos_P.csv` | Los 17 requisitos `P-` (entrada del script) | — |
| `BD-PIMS-UNSA_Modelo_institucional_y_CAP_sintetico.md` | **Paso C.** Unidades por periodo, cuándo nace la OPDP (2019 nadie · 2022 encargo · 2025 OPDP), roles del PIMS, CAP sintético, usuarios y procesos | v1.0 (falta el visto bueno del equipo) |
| `BD-PIMS-UNSA_semilla_unidades_por_periodo.csv` · `_usuarios_cargos_CAP.csv` · `_procesos.csv` | 21 unidades, 28 usuarios sintéticos con historia de cargos, 11 procesos | — |
| `generar_BD-PIMS-UNSA_datos_institucionales.py` → `BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql` | Roles y permisos, usuarios (contraseña inutilizable), perfiles y procesos. Se carga después del esquema. | Generado: no editar a mano. Probado en PostgreSQL 16 (2026-12-02): 4 roles, 28 usuarios (23 activos), 11 procesos, sin errores |

**Referencia (no es de la UNSA):** `InformeInformacion/GESTITEL_Referencia_BD_PIMS/` contiene el volcado original, los Anexos 01–06 y la guía de qué tablas lee y escribe el agente.

| `simulacion_2019_2026_datos.py` | **Paso D. Historia 2019–2026** (única fuente): 11 auditorías, hallazgos con continuidad entre años, versiones de los 33 documentos, incidentes, capacitaciones y riesgos | v1.0 (falta el visto bueno del equipo) |
| `generar_BD-PIMS-UNSA_simulacion_2019-2026.py` → `BD-PIMS-UNSA_simulacion_2019-2026_PostgreSQL.sql` | Valida la historia (C1–C8, versiones citadas, imparcialidad) y genera el `.sql` y `simulacion/clave/clave_historial_2019-2026.md` | Generado: no editar a mano. Probado en PostgreSQL 16 (2026-12-02): 11 auditorías, 71 ítems, 26 hallazgos, 190 versiones (33 documentos; vuelto a probar el 2026-12-09), 19 incidentes, 15 capacitaciones, 37 riesgos (24 del periodo 2026) |

| `registros_anexo_a_datos.py` | **Bloque 3 de formularios (2026-12-09).** Registros del Anexo A (única fuente, también de SIM-PIMS-21 a 28): 10 activos de datos personales, sus EIPD, 12 transferencias y divulgaciones, 54 consentimientos, 125 solicitudes ARCO-P (2022–2026, coherentes con OBJ-1), encargados, avisos y eliminaciones. Titulares solo con datos de relleno. Días hábiles sin feriados nacionales ni Jueves y Viernes Santo. El agente audita estas tablas con consultas (`agente/registros.py`, RG-01 a RG-08) y no con las exportaciones SIM-PIMS-21, 22, 25, 27 y 28 (`simulacion/registros/`) | v1.1 (falta el visto bueno del equipo) |
| `generar_BD-PIMS-UNSA_registros_anexo_A.py` → `BD-PIMS-UNSA_registros_anexo_A_PostgreSQL.sql` | Llena `core_asset`, `core_personaldataimpactassessment`, `core_personaldataoperation`, `core_consent`(+`history`) y `core_arcorequest`(+`history`), que estaban vacías | Generado: no editar a mano. Probado en PostgreSQL 16 (2026-12-09): 0 errores |

**Orden de carga:** esquema → datos institucionales → simulación 2019–2026 → registros del Anexo A.

**Documentos de cada versión (paso D, segunda parte):** `simulacion/generar_documentos_SIM-PIMS_2019-2026.py` lee este mismo módulo de datos y escribe las 190 versiones que figuran en `core_documentversion.file` (33 vigentes en `simulacion/documentos/`, 157 anteriores en `simulacion/documentos/historico/`).

**Lector para el agente (paso E):** `agente/bd.py` lee estos volcados SQL sin PostgreSQL (sentencias INSERT y bloques COPY). No lee `simulacion_2019_2026_datos.py`, que contiene los resultados esperados, ni la clave. El agente escribe sus resultados en `resultados_agente/…/carga_BD-PIMS-UNSA.sql`, que se carga encima de las tres capas (probado en PostgreSQL 16 el 2026-12-02 con respuestas simuladas).
