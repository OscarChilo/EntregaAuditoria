# BD-PIMS-UNSA — Modelo de datos del PIMS de la UNSA

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.**
>
> Describe la base de datos del **Sistema PIMS-UNSA**: qué guarda cada tabla, con qué nombre se la llama en el proyecto, qué agente la mantiene y qué unidad de la UNSA es responsable de ella.
> - **Esquema:** `pims_unsa` en `BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql`.
> - **Origen:** esquema de referencia de GESTITEL (`InformeInformacion/GESTITEL_Referencia_BD_PIMS/`), adaptado por `generar_BD-PIMS-UNSA_desde_referencia.py`.
> - **Detalle columna por columna:** `GESTITEL_Anexo02_Diccionario_de_datos.md` (el esquema es el mismo).

## 1. Nombres: cómo referirse a cada cosa

| Término del proyecto | Qué es | Nombre técnico |
|---|---|---|
| **Sistema PIMS-UNSA** | Software de gestión del PIMS de la UNSA (instancia `unsa.27k.pe`, construida sobre GESTITEL) | — |
| **BD-PIMS-UNSA** | Su base de datos PostgreSQL | base `bd_pims_unsa`, esquema `pims_unsa` |
| **Tabla** | Se nombra por su **nombre lógico** en los textos y por su **nombre técnico** en las consultas | p. ej., «Hallazgos de auditoría» = `core_auditfinding` |
| **GESTITEL** | Solo el **producto de referencia** del que se heredan el esquema y las semillas | carpeta `GESTITEL_Referencia_BD_PIMS/` |

**Por qué se conservan los nombres técnicos (`core_*`) y las columnas en inglés:**
- el docente pidió los datos sintéticos «con referencia a la base de datos de GESTITEL» (tablas `core_audit`, `core_auditchecklistitem`, `core_auditfinding`, `core_auditactionplan`);
- cambiarlos rompería la correspondencia con el diccionario y con la aplicación;
- la adaptación a la UNSA está en los **datos**: institución, semillas, catálogos, unidades, cargos y usuarios.

## 2. Qué se adaptó respecto de la referencia

| Elemento | Referencia (GESTITEL) | BD-PIMS-UNSA |
|---|---|---|
| Esquema de la organización | `demo` («Empresa Demo») | `pims_unsa` («Universidad Nacional de San Agustín de Arequipa (SIMULACIÓN ACADÉMICA)»), correo `pims@unsa-simulada.example`, dominio `pims-unsa.localhost` |
| Norma | ISO/IEC 27001:2022 + 27701:2025 integradas | Igual (`ISO27001_27701_INT`) |
| Matriz de brecha | 69 requisitos redactados para el SGSI | 69 redactados para **SGSI/PIMS** + **17 requisitos `P-`** propios de 27701 = **86** (`BD-PIMS-UNSA_Matriz_de_brecha_requisitos_cl4-10.md`) |
| Categorías de documento | Política, Procedimiento, Instructivo, Formato, Registro | + **Resolución, Acta, Plan o programa, Informe** |
| Periodo de riesgos | «Periodo inicial» 2026-10-21 a 2027-10-21 | «Periodo de evaluación 2026» (2026-01-01 a 2026-12-31). Los de 2019–2025 se agregan en el paso D. |
| Relevancia FONAFE | Apagada | Apagada (la UNSA no está bajo FONAFE) |
| Usuarios, roles, procesos | Vacíos | **Paso C:** 4 roles, 27 usuarios sintéticos, 10 procesos (`BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql`) |
| Documentos, auditorías, riesgos, incidentes | Vacíos | Paso D |

## 3. Tablas por módulo

Agentes: **AUD** Auditoría · **DOC** Gestión de Documentos · **DyP** Datos y Procesos · **RIE** Riesgos · **INC** Incidentes · **CON** Consentimiento · **CAP** Capacitación · **IND** Indicadores · **ACC** Acciones Correctivas.

Las unidades responsables vienen del organigrama 2022. La de protección de datos (**OPDP**) es una creación simulada de 2025; antes la función estuvo en la OUIS (2019–2022) y en la Secretaría General por encargo (2022–2025). Ver `BD-PIMS-UNSA_Modelo_institucional_y_CAP_sintetico.md` §2.

### 3.1 Auditorías (las escribe el Agente de Auditoría)

| Nombre lógico | Tabla | Agente | Unidad responsable | Uso en la auditoría |
|---|---|---|---|---|
| Auditorías | `core_audit` | **AUD** | Oficina de Gestión de la Calidad (Unidad de Acreditación y Mejora Continua) | Programa (C1) y plan |
| Ítems de la lista de verificación | `core_auditchecklistitem` | **AUD** | Ídem | Criterio, evidencia y resultado (C2, C3) |
| Hallazgos de auditoría | `core_auditfinding` | **AUD** | Ídem | N / O / M con código HAL (C4) |
| Planes de acción de los hallazgos | `core_auditactionplan` | AUD → **ACC** | Dueño del proceso auditado | Seguimiento (C5) |

### 3.2 Evidencia que lee el Agente de Auditoría

| Módulo | Nombre lógico | Tabla(s) | Agente | Unidad responsable |
|---|---|---|---|---|
| Documentos | Documentos del PIMS / Versiones de documento | `core_document` / `core_documentversion` | DOC | Secretaría General (Unidad de Trámite Documentario) + OPDP |
| Procesos e inventario | Procesos / Activos de información | `core_process` / `core_asset` | DyP | Dueños de proceso / OTI |
| Matriz de brecha | Requisitos de cl. 4–10 | `core_gaprequirement` | AUD / RIE | OPDP |
| Declaración de aplicabilidad | Controles del Anexo A / Evaluación de controles | `core_annexacontrol` / `core_gapannexaassessment` | RIE | OPDP + OTI (A.3) |
| Riesgos | Periodos / Evaluaciones de riesgo / Controles / Tratamientos y actividades | `core_riskperiod` / `core_riskevaluation` (+ `core_riskevaluationasset`) / `core_riskcontrol` / `core_risktreatment`, `core_risktreatmentactivity` | RIE | OPDP + dueños de proceso |
| Metodología | Matriz de evaluación, niveles, rangos de riesgo y de tasación | `core_evaluationmatrix`, `core_matrixlevel`, `core_riskrange`, `core_appraisalrange` | RIE | OPDP |
| Evaluación de impacto (EIPD) | Evaluaciones de impacto / Operaciones sobre datos personales | `core_personaldataimpactassessment` / `core_personaldataoperation` | DyP / RIE | OPDP |
| Consentimientos | Consentimientos de titulares / Historial | `core_consent` / `core_consenthistory` | CON | Dueños de proceso (Admisión, Servicios Académicos, Bienestar) |
| Solicitudes ARCO-P | Solicitudes / Adjuntos / Historial | `core_arcorequest` / `core_arcoattachment` / `core_arcohistory` | CON | Secretaría General (Atención al Usuario) + OPDP |
| Incidentes | Incidentes / Acciones / Adjuntos / Historial / Destinatarios | `core_incident` / `core_incidentaction` / `core_incidentattachment` / `core_incidenthistory` / `core_incidentrecipient` | INC | OTI + OPDP |
| Capacitación | Capacitaciones / Preguntas / Asignaciones / Intentos / Certificados | `core_training` / `core_trainingquestion` (+ opciones) / `core_trainingassignment` / `core_trainingexamattempt` / `core_certificate` | CAP | Unidad de Recursos Humanos + OPDP |
| Tablero | Metas / Foto mensual | `core_dashboardtarget` / `core_dashboardsnapshot` | IND | Oficina de Planeamiento, Presupuesto y Modernización |
| Configuración | Catálogos / Ítems / Ajustes | `core_systemcatalog` / `core_systemcatalogitem` / `core_systemsettings` | — | OTI |
| Bitácora | Bitácora de seguridad | `core_securitylog` | — (sistema) | OTI |
| Identidad | Usuarios / Perfiles / Roles | `auth_user` / `core_userprofile` / `core_roleprofile` | — | OTI + Unidad de Recursos Humanos (cargados en el paso C) |

**Datos personales:** `core_incident` (representante, contacto del oficial de datos), `core_arcorequest` y `core_consent`.
- Solo se cargan con datos sintéticos.
- El agente cita su código, no su contenido (convención C8).

## 4. Unidades con nombre según el año (para los datos 2019–2026)

| Hasta 2021 (Estatuto) | Desde 2022 (organigrama ROF 2022) |
|---|---|
| Oficina Universitaria de Informática y Sistemas (OUIS) | Oficina de Tecnologías de la Información (OTI) |
| Oficina Universitaria de Calidad | Oficina de Gestión de la Calidad |
| Oficina Universitaria de Asesoría Legal | Oficina de Asesoría Jurídica |
| Oficina Universitaria de Planeamiento | Oficina de Planeamiento, Presupuesto y Modernización |

Las filas de cada año usan el nombre vigente ese año en `involved_areas`, `area` y `responsible` (convención C1).
