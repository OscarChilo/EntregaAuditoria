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
| FOR-PIMS-06 | `FOR-PIMS-06_Declaracion_de_aplicabilidad_Anexo_A.md` | 06 Declaración de aplicabilidad | 6.1.3 e) | Criterio de la Parte 2 de la lista |
| FOR-PIMS-03 | `FOR-PIMS-03_Alcance_del_PIMS.md` | 03 Alcance del SGSI | 4.1, 4.3 | Alcance de la auditoría |
| FOR-PIMS-02 | `FOR-PIMS-02_Requisitos_legales_y_partes_interesadas.md` | 02 Identificación de requisitos (procedimiento y lista) | 4.2 · A.3.13 | Criterios legales |
| FOR-PIMS-00 | `FOR-PIMS-00_Control_de_informacion_documentada.md` | 00 Control de documentos y registros | 7.5 · A.3.14 | Regla de versiones 2019 / 2022 / 2025 |
| FOR-PIMS-11 | `FOR-PIMS-11_Acta_de_revision_por_la_direccion.md` | 11 Minutas de revisión por la dirección | 9.3 | Destino de los resultados de auditoría |
| — | `REF-PIMS-01_Matriz_integracion_ISO-27001_27701_42001.md` | **Nuevo** | Consigna del docente | Informe final, paso D |
| — | `REF-PIMS-02_Diagrama_implementacion_PIMS_ISO-27701-2025.md` | Diagrama de implementación 27001:2013 | Cl. 4–10 + Anexo A | Mapa paso → formulario → tabla de la BD-PIMS-UNSA → agente |

**No adaptados** (formularios 01, 04, 05, 07, 09: plan del proyecto, política, riesgos, tratamiento, capacitación). Corresponden a otros agentes (Riesgos, Capacitación, Gestión de Documentos). El Agente de Auditoría solo los **audita** como evidencia.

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

`formatos_salida_agente/` contiene los formatos de salida que el agente ya produce. Estos formularios son los **documentos del sistema de gestión** que los respaldan. Cuando el equipo los apruebe:

- `formatos_salida_agente/informe_auditoria.md` → reemplazarlo por FOR-PIMS-10-A4;
- `formatos_salida_agente/programa_auditoria.md` → reemplazarlo por FOR-PIMS-10-A1;
- `formatos_salida_agente/lista_verificacion.md` → agregarle las columnas «Pregunta» y «Revisión humana» de FOR-PIMS-10-A3.

Estos reemplazos se harán en el paso E (ajustes al agente), para no romper las ejecuciones guardadas.
