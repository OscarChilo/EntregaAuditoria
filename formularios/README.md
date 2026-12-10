# Formularios del PIMS adaptados a ISO/IEC 27701:2025

Esta carpeta contiene los formularios ISO 27001:2013 que entregó el docente (`InformeInformacion/DOCENTE_Formularios_ISO-IEC-27001-2013/`), **adaptados a ISO/IEC 27701:2025** para el Agente de Auditoría. Cada formulario conserva el número del original para que se pueda rastrear su origen.

**Estado: plantillas sin poblar** (paso B de la hoja de ruta). Los campos `{{…}}` se completan en el paso D, con datos sintéticos 2019–2026 y el esquema de la BD-PIMS-UNSA.

## Índice

| Código | Archivo | Origen (formulario 27001:2013) | Requisito 27701:2025 | Lo usa |
|---|---|---|---|---|
| FOR-PIMS-10 | `FOR-PIMS-10_Procedimiento_de_auditoria_interna.md` | 10 Procedimiento para auditoría interna | 9.2 + ISO 19011:2026 | Agente de Auditoría (procedimiento base) |
| FOR-PIMS-10-A1 | `FOR-PIMS-10-A1_Programa_de_auditoria_plurianual_2019-2026.md` | 10 Apéndice 1 Programa anual | 9.2.2 · 19011 cl. 5 | Programa plurianual 2019–2026 |
| FOR-PIMS-10-A2 | `FOR-PIMS-10-A2_Plan_de_auditoria.md` | **Nuevo** | 9.2.2 a) · 19011 6.3.2 | Entrada del agente (`plan_AUD-*.json`, `core_audit`) |
| FOR-PIMS-10-A3 | `FOR-PIMS-10-A3_Lista_de_verificacion.md` | 10 Apéndice 3 Lista de apoyo | cl. 4–10 + Anexo A | Salida de SK-02 (`core_auditchecklistitem`) |
| FOR-PIMS-10-A4 | `FOR-PIMS-10-A4_Informe_de_auditoria.md` | 10 Apéndice 2 Informe | 9.2.2 c) · 19011 6.5.1 | Salida de SK-04 |
| FOR-PIMS-10-A5 | `FOR-PIMS-10-A5_Seguimiento_de_hallazgos_entre_auditorias.md` | **Nuevo** | 10.2 d) · 19011 6.7 | Seguimiento entre años |
| FOR-PIMS-10-A6 | `FOR-PIMS-10-A6_Registro_de_auditores_calificados.md` | **Nuevo** (bloque 2) | 7.2 · 9.2.2 · 19011 cl. 7 | Auditores habilitados, formación, experiencia, evaluación y restricciones; lo usa el caso 10 del asistente (SIM-PIMS-18) |
| FOR-PIMS-10-A7 | `FOR-PIMS-10-A7_Actas_de_reuniones_de_apertura_y_cierre.md` | **Nuevo** (bloque 2) | 9.2.2 · 19011 6.4.3, 6.4.10 | Registro firmado de las reuniones; el asistente genera el borrador (SIM-PIMS-19) |
| FOR-PIMS-10-A8 | `FOR-PIMS-10-A8_Evaluacion_anual_del_programa_de_auditoria.md` | **Nuevo** (bloque 2) | 9.2.2 · 19011 5.6, 5.7 | Cumplimiento, resultados, imparcialidad y mejoras del programa (SIM-PIMS-20) |
| FOR-PIMS-06 | `FOR-PIMS-06_Declaracion_de_aplicabilidad_Anexo_A.md` | 06 Declaración de aplicabilidad | 6.1.3 e) | Criterio de la Parte 2 de la lista |
| FOR-PIMS-03 | `FOR-PIMS-03_Alcance_del_PIMS.md` | 03 Alcance del SGSI | 4.1, 4.3 | Alcance de la auditoría |
| FOR-PIMS-02 | `FOR-PIMS-02_Requisitos_legales_y_partes_interesadas.md` | 02 Identificación de requisitos (procedimiento y lista) | 4.2 · A.3.13 | Criterios legales |
| FOR-PIMS-00 | `FOR-PIMS-00_Control_de_informacion_documentada.md` | 00 Control de documentos y registros | 7.5 · A.3.14 | Regla de versiones 2019 / 2022 / 2025 |
| FOR-PIMS-11 | `FOR-PIMS-11_Acta_de_revision_por_la_direccion.md` | 11 Minutas de revisión por la dirección | 9.3 | Destino de los resultados de auditoría |
| FOR-PIMS-12 | `FOR-PIMS-12_Conformacion_del_comite_CPSI.md` | **Nuevo** (bloque 1) | 5.1, 5.3 | Presidente, secretaría técnica y miembros por periodo; el asistente resuelve «Secretaría del CPSI» y convoca al comité (SIM-PIMS-15) |
| FOR-PIMS-13 | `FOR-PIMS-13_Matriz_RACI_del_PIMS.md` | **Nuevo** (bloque 1) | 5.3 | Responsable de cada actividad del PIMS (SIM-PIMS-16) |
| FOR-PIMS-14 | `FOR-PIMS-14_Matriz_de_comunicaciones.md` | **Nuevo** (bloque 1) | 7.4 · 19011 6.3–6.6 · A.2.5 | Qué, cuándo, a quién y cómo; regla de las comunicaciones de la auditoría (SIM-PIMS-17) |
| FOR-PIMS-15 | `FOR-PIMS-15_Registro_de_consentimientos.md` | **Nuevo** (bloque 3) | A.1.2.4 · A.1.2.5 · A.1.3.5 | Muestreo de consentimientos con fecha, aviso y evidencia (SIM-PIMS-21; `core_consent`) |
| FOR-PIMS-16 | `FOR-PIMS-16_Registro_de_evaluaciones_de_impacto_EIPD.md` | **Nuevo** (bloque 3) | A.1.2.6 | EIPD por activo, conclusión y riesgo residual (SIM-PIMS-22; `core_personaldataimpactassessment`) |
| FOR-PIMS-17 | `FOR-PIMS-17_Registro_de_encargados_corresponsables_y_convenios.md` | **Nuevo** (bloque 3) | A.1.2.7 · A.1.2.8 · A.2.2 | Contratos de encargo, corresponsables y convenios en los que la UNSA es encargada (SIM-PIMS-23) |
| FOR-PIMS-18 | `FOR-PIMS-18_Matriz_de_avisos_de_privacidad.md` | **Nuevo** (bloque 3) | A.1.3.3 · A.1.3.4 | Contenido mínimo de cada aviso, elemento por elemento (SIM-PIMS-24) |
| FOR-PIMS-19 | `FOR-PIMS-19_Registro_de_solicitudes_ARCO-P.md` | **Nuevo** (bloque 3) | A.1.3.7 · A.1.3.9 · A.1.3.10 | Casos, plazos y respuesta dada (SIM-PIMS-25; `core_arcorequest`) |
| FOR-PIMS-20 | `FOR-PIMS-20_Tabla_de_conservacion_y_registro_de_eliminaciones.md` | **Nuevo** (bloque 3) | A.1.4.7 · A.1.4.8 · A.1.4.9 | Plazos y eliminaciones con constancia (SIM-PIMS-26) |
| FOR-PIMS-21 | `FOR-PIMS-21_Registro_de_transferencias_y_divulgaciones.md` | **Nuevo** (bloque 3) | A.1.5.2 a A.1.5.5 | Países, bases y cada transferencia o divulgación (SIM-PIMS-27; `core_personaldataoperation`) |
| FOR-PIMS-22 | `FOR-PIMS-22_Inventario_de_activos_de_datos_personales.md` | **Nuevo** (bloque 3) | 27001 5.9 · A.1.2.9 | Universo de activos para cruzar con el RAT (SIM-PIMS-28; `core_asset`) |
| FOR-PIMS-01 | `FOR-PIMS-01_Plan_del_proyecto_y_planificacion_de_cambios.md` | 01 Plan del proyecto (adaptado, bloque 4) | 6.3 · 6.2 | Cambios planificados frente a lo ejecutado (SIM-PIMS-30) |
| FOR-PIMS-04 | `FOR-PIMS-04_Politica_de_privacidad.md` | 04 Política de seguridad (adaptado, bloque 4) | 5.2 · 5.1 · 7.3 | Compromisos de la política (SIM-PIMS-02) |
| FOR-PIMS-05 | `FOR-PIMS-05_Metodologia_de_evaluacion_y_tratamiento_de_riesgos.md` | 05 Metodología y apéndice 3 (adaptado, bloque 4) | 6.1.2 · 6.1.3 · 8.2 | Escalas y criterios de aceptación (SIM-PIMS-04) |
| FOR-PIMS-05-A1 | `FOR-PIMS-05-A1_Cuadros_de_evaluacion_y_tratamiento_de_riesgos.md` | 05 Apéndices 1 y 2 (adaptado, bloque 4) | 6.1.2 · 6.1.3 · 8.2 · 8.3 | Riesgos que priorizan el programa (SIM-PIMS-29; `core_riskevaluation`) |
| FOR-PIMS-07 | `FOR-PIMS-07_Plan_de_tratamiento_de_riesgos.md` | 07 Plan de tratamiento (adaptado, bloque 4) | 6.1.3 · 8.3 | Acciones, aprobación y riesgo residual (SIM-PIMS-05) |
| FOR-PIMS-09 | `FOR-PIMS-09_Plan_de_capacitacion_y_registro_de_competencias.md` | 09 Plan de capacitación (adaptado, bloque 4) | 7.2 · 7.3 | Competencia y eficacia por persona (SIM-PIMS-07 y 31) |
| FOR-PIMS-23 | `FOR-PIMS-23_Objetivos_de_privacidad_y_plan.md` | **Nuevo** (bloque 4) | 6.2 | Elementos de cada objetivo (SIM-PIMS-06) |
| FOR-PIMS-24 | `FOR-PIMS-24_Registro_de_medicion_de_indicadores.md` | **Nuevo** (bloque 4) | 9.1 | Mediciones y análisis registrados (SIM-PIMS-32) |
| FOR-PIMS-25 | `FOR-PIMS-25_Solicitud_de_accion_correctiva.md` | **Nuevo** (bloque 4) | 10.2 · 19011 6.7 | Lo que el agente entrega a Acciones Correctivas (SIM-PIMS-14) |
| — | `REF-PIMS-01_Matriz_integracion_ISO-27001_27701_42001.md` | **Nuevo** | Consigna del docente | Informe final, paso D |
| — | `REF-PIMS-02_Diagrama_implementacion_PIMS_ISO-27701-2025.md` | Diagrama de implementación 27001:2013 | Cl. 4–10 + Anexo A | Mapa paso → formulario → tabla de la BD-PIMS-UNSA → agente |

**Formularios del docente no usados:** ninguno. Los 01, 04, 05, 07 y 09 se adaptaron en el bloque 4 (decisión del usuario, 2026-12-09: aunque correspondan a otros agentes, los hacemos nosotros en versión sintética, porque los formularios poblados son la base de lo que el agente audita).

**Plan de formularios (2026-12-09):** bloque 1 gobierno (FOR-PIMS-12 a 14, hecho) · bloque 2 auditoría (FOR-PIMS-10-A6 a A8, hecho) · bloque 3 registros del Anexo A (FOR-PIMS-15 a 22, hecho: consentimientos, EIPD, encargados y convenios, avisos, ARCO-P, conservación, transferencias, activos; poblados en SIM-PIMS-21 a 28 y en la BD-PIMS-UNSA) · bloque 4 gestión del PIMS (hecho: FOR-PIMS-01, 04, 05, 05-A1, 07, 09, 23, 24, 25 y FOR-PIMS-02 poblado; SIM-PIMS-29 a 33). **Todos los formularios tienen versión poblada en `simulacion/documentos/` (33 documentos, 190 versiones).**

## Criterios de adaptación

1. **Norma:** las referencias a ISO 27001:2013, ISO 22301 y BS 25999-2 se reemplazan por las cláusulas o controles de ISO/IEC 27701:2025. Las directrices de auditoría se toman de ISO 19011:2026.
2. **Privacidad:** se agregan los titulares de IIP (4.2), el rol responsable / encargado (4.1) y los riesgos para los titulares (6.1.2).
3. **Línea de tiempo:** cada formulario tiene un historial con las versiones 1.x (2019), 2.x (2022) y 3.x (2025), según la regla de FOR-PIMS-00 §4.
4. **BD-PIMS-UNSA:** los campos de auditoría coinciden con `core_audit`, `core_auditchecklistitem`, `core_auditfinding` y `core_auditactionplan`. **Confirmado con el Anexo 02** (2026-12-02); ver `InformeInformacion/GESTITEL_Referencia_BD_PIMS/README.md`.
5. **Roles:** OPDP, CPSI, OUIS y dueños de proceso se tomaron de SIM-PIMS-03. Su versión definitiva por periodo está en `bd_pims_unsa/BD-PIMS-UNSA_Modelo_institucional_y_CAP_sintetico.md` (paso C); los formularios se pueblan con ella en el paso D.
6. **Nada inventado como hecho:** las normas peruanas y las fechas no confirmadas en la carpeta llevan «por verificar».

## Pendientes de verificar

| Punto | Dónde | Cómo verificar |
|---|---|---|
| Equivalencia A.7 / B.8 (2019) → A.1 / A.2 (2025) deducida por numeración | FOR-PIMS-06, columna «ID 2019» con `*` | PDF de ISO/IEC 27701:2019, o tabla oficial si existe |
| ~~A.3.11: el título de la Tabla A.3 no coincide con el de la Tabla F.1~~ | FOR-PIMS-06 §3 | **Resuelto** con la BD-PIMS-UNSA: A.3.11 = 27001:2022 5.24 |
| ~~Números de control de ISO/IEC 27001:2022~~ | FOR-PIMS-06, matriz §3.1 | **Resuelto:** los 29 coinciden con `core_annexacontrol.equivalent_controls` del Sistema PIMS-UNSA |
| Normas peruanas R-02 a R-09 y nuevo reglamento | FOR-PIMS-02 §3 | El Peruano / gob.pe |

## Relación con `formatos_salida_agente/`

`formatos_salida_agente/` contiene los **archivos de trabajo** del agente, con los campos de las tablas del Sistema PIMS-UNSA: listas, hallazgos y planes en CSV, el script SQL y el informe técnico. Estos formularios son los **documentos del sistema de gestión** que exige el procedimiento FOR-PIMS-10.

**Desde el agente v0.8 (2026-12-09)**, `agente/formularios_pims.py` llena con los resultados de cada ejecución los formularios que el procedimiento manda usar:

| Paso de FOR-PIMS-10 | Formulario lleno | De dónde salen los datos |
|---|---|---|
| 6.2 Revisión de la información documentada | **FOR-PIMS-10-A3** Lista de verificación: preguntas de esta plantilla, aplicabilidad según la declaración entregada, resultado, evidencia y revisión humana | `lista_verificacion.csv`, `seguimiento.csv` |
| 6.8 Informe | **FOR-PIMS-10-A4** Informe: contenidos a)–k) de 19011 6.5.1, resumen por tabla, grado de cumplimiento, conclusiones de SK-04 y firma | plan, `hallazgos.csv`, `plan_accion.csv`, `informe_auditoria.md` |
| 6.10 Seguimiento | **FOR-PIMS-10-A5** Seguimiento entre auditorías e indicadores para 9.3.2 d) | `seguimiento.csv`, `hallazgos.csv`, `plan_accion.csv` |

Se generan dos versiones:
- el **borrador**, con las propuestas del agente, en `formularios_pims/` de cada ejecución nueva;
- la **revisada**, que aplica `revision_equipo.csv`: el hallazgo confirmado queda, el reclasificado cambia de clase, el descartado sale y el pendiente se marca con ⚠. Mientras quede algún pendiente, su estado es «no apto para firma».

Ambas se descargan en la app (Informes y formularios → Formularios del PIMS) o con `python -m agente.formularios_pims <ejecución> [--revisado]`. El agente no firma: los campos de aprobación quedan para el auditor líder. FOR-PIMS-10-A1 (programa plurianual) sigue saliendo como `programa_auditoria.md`.
