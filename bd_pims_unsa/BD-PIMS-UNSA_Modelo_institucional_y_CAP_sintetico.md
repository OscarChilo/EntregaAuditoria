# BD-PIMS-UNSA — Modelo institucional y CAP sintético (paso C)

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Las personas, nombres, correos y fechas de designación son ficticios.
> Las unidades vienen de documentos reales: Estatuto (art. 155, 160 y 190) y organigrama ROF 2022.
> - **Fuentes:** `InformeInformacion/UNSA_Documentos_institucionales/` (`UNSA_Estatuto_texto_2017.md`, `UNSA_Organigrama_ROF-2022.md`).
> - **Datos:** los tres CSV `BD-PIMS-UNSA_semilla_*` de esta carpeta.
> - **Carga:** `generar_BD-PIMS-UNSA_datos_institucionales.py` → `BD-PIMS-UNSA_datos_institucionales_PostgreSQL.sql`.
> - Versión 1.0 · 2026-12-02 · pendiente del visto bueno del equipo.

## 1. Qué es este CAP y qué no es

La UNSA **no tiene un CAP** en las fuentes, así que se hizo uno **sintético y acotado**. Solo incluye los cargos que intervienen en el PIMS:
- alta dirección;
- unidades que dan soporte al sistema;
- dueños de los procesos del alcance;
- equipo auditor.

No es la planilla completa de la universidad. Siguiendo la decisión del 2026-11-25, **no se usan ni el ROF ni el MOF**: las funciones salen del Estatuto y de la cláusula 5.3 de ISO/IEC 27701:2025.

## 2. Decisión: cuándo existe un responsable de protección de datos

Hoy la UNSA no tiene una unidad de protección de datos (`UNSA_Organigrama_ROF-2022.md` §6). La simulación la crea en tres etapas, una por ciclo trienal. Así, el agente encuentra en cada ciclo una situación distinta que auditar.

| Ciclo (versión) | Quién responde por la privacidad | Base (simulada) | Lo que debería ver la auditoría |
|---|---|---|---|
| **1 · 2019–2021 (1.x)** | Nadie designado. El PIMS se monta como extensión del SGSI y lo coordina el **jefe de la OUIS**. Asesoría Legal opina caso por caso. | Resolución rectoral simulada de 2019 que amplía el Comité de Seguridad de la Información (CSI) | **No conformidad de 5.3.** La responsabilidad de privacidad no está asignada, y quien implementa los controles técnicos es también quien coordina el PIMS. |
| **2 · 2022-07 a 2025-03 (2.x)** | **Oficial de datos personales por encargo**: la jefa de la Unidad de Trámite Documentario y Atención al Usuario (Secretaría General), a tiempo parcial. El comité pasa a ser el **CPSI**. | Reorganización del ROF 2022. Para entidades públicas, la figura del oficial de datos personales ya venía del reglamento de la Ley de Gobierno Digital (D.S. 029-2021-PCM, **por verificar**). | **Observación de 5.3 y 7.1.** El encargo es parcial y no tiene recursos propios. |
| **3 · 2025-04 en adelante (3.x)** | **Oficina de Protección de Datos Personales (OPDP)**, que depende del Rectorado. Su jefa es la **Oficial de Datos Personales**. | **Nuevo reglamento de la Ley N.° 29733 (D.S. 016-2024-JUS)**: publicado el 2024-11-30, vigente desde el 2025-03-30, deroga el D.S. 003-2013-JUS. La designación se comunica a la Autoridad (plazo **por verificar** en el texto oficial). Resolución de Consejo Universitario simulada de 2025. | El requisito queda atendido en 2025. En 2026 vuelven a aparecer los vacíos sembrados de SIM-PIMS-03 y SIM-PIMS-12 (S-03, S-11). |

**Por qué el encargo de 2022 no se dio a la Oficina de Gestión de la Calidad**, como sugería una de las opciones del organigrama:
- esa oficina aloja al **equipo auditor interno** (§4);
- si administrara el PIMS, se auditaría a sí misma (19011 cl. 4 e), imparcialidad).
- Por eso se eligió la Secretaría General, que ya atiende las solicitudes de los ciudadanos.

## 3. Unidades por periodo

Fuente: `BD-PIMS-UNSA_semilla_unidades_por_periodo.csv`. Los registros de cada año usan el nombre vigente ese año (convención C1).

| Código | 2019–2021 (Estatuto) | Desde 2022 (ROF 2022) |
|---|---|---|
| OTI | Oficina Universitaria de Informática y Sistemas (OUIS) | Oficina de Tecnologías de la Información (OTI), con dos unidades |
| CAL / CAL-ACR | Oficina Universitaria de Calidad (Acreditación) | Oficina de Gestión de la Calidad / Unidad de Acreditación y Mejora Continua |
| AJ | Oficina Universitaria de Asesoría Legal | Oficina de Asesoría Jurídica |
| PLAN | Oficina Universitaria de Planeamiento | Oficina de Planeamiento, Presupuesto y Modernización |
| SG / SG-TDA | Secretaría General | Secretaría General / Unidad de Trámite Documentario y Atención al Usuario |
| ADM | Dirección Universitaria de Admisión | Dirección de Admisión |
| SAC | Dirección Universitaria de Formación Académica (correspondencia **por verificar**) | Dirección de Servicios Académicos |
| BIE | Subdirección de Bienestar Universitario (DIGA) | Unidad de Salud y Psicopedagogía (Dirección de Bienestar Universitario) |
| EGR | Dirección Universitaria de Desarrollo Estudiantil | Unidad de Desarrollo Estudiantil, del Egresado y Graduado |
| RRHH | Subdirección de Recursos Humanos | Unidad de Recursos Humanos |
| INV | Dirección Universitaria de Gestión de la Investigación | Dirección de Investigación |
| OPDP | — | **Oficina de Protección de Datos Personales**: creación simulada (2025-04) |
| CPBS | Oficina Universitaria de Producción de Bienes y Servicios | Unidad de Centros de Producción de Bienes y/o Servicios (incluye el **Centro de Idiomas**, rol de encargado) |

## 4. Roles del PIMS (cl. 5.3) por cargo

| Rol del PIMS | Cargo que lo ejerce | Desde–hasta |
|---|---|---|
| Alta dirección (5.1) | Rector(a), vicerrectores académico y de investigación | Todo el periodo (la gestión rectoral cambia en 2021-07) |
| Comité: CSI (2019–2021), luego CPSI | Lo preside el **Director General de Administración**. Lo integran el jefe de la OUIS u OTI, la asesora legal y el coordinador del PIMS. | Todo el periodo |
| Coordinador del PIMS | Jefe de la OUIS → oficial por encargo (Secretaría General) → jefa de la OPDP | 2019–2022-06 → 2022-07 a 2025-03 → 2025-04 en adelante |
| Responsable de seguridad de la información (Anexo A, Tabla A.3) | Jefe de la OUIS u OTI, con sus dos unidades desde 2022 | Todo el periodo |
| Dueños de proceso | Directores y jefes de Admisión, Servicios Académicos, Salud y Psicopedagogía, Egresados, Investigación, Recursos Humanos, Trámite Documentario y Centro de Idiomas | Todo el periodo |
| Responsable del programa de auditoría (19011 5.4) | Jefa de la Oficina de Calidad (Gestión de la Calidad desde 2022) | Todo el periodo |
| Equipo auditor interno | Auditor líder y auditores de la Unidad de Acreditación y Mejora Continua. El equipo cambia en 2024 (sale una auditora y entra un auditor). | Todo el periodo |
| Auditor externo | Organismo de certificación simulado, con acceso temporal en cada auditoría trienal | 2019-11, 2022-11, 2025-11 |
| Asesoría legal | Jefa de Asesoría Legal / Asesoría Jurídica | Todo el periodo |
| Indicadores (9.1) | Jefa de Planeamiento | Todo el periodo |

**Desvío sembrado para 2026 (clave S-11):**
- De 2019 a 2025, el auditor líder es de la Oficina de Gestión de la Calidad.
- En 2026, el programa SIM-PIMS-12 asigna como auditora líder a la jefa de la OPDP, que administra el PIMS. Eso viola la imparcialidad, y el agente debe detectarlo.
- La continuidad 2019–2025 hace que el desvío se vea con claridad.

## 5. Usuarios sintéticos y roles del Sistema PIMS-UNSA

Fuente: `BD-PIMS-UNSA_semilla_usuarios_cargos_CAP.csv`, con 28 usuarios: 25 internos y 3 auditores externos temporales.

| Rol de la plataforma (`auth_group`) | Permisos (`auth_permission` de la app `core`) | Usuarios |
|---|---|---|
| **Administrador** | Todos | Jefa de la OPDP |
| **Auditor** | Ver todo + crear y modificar `core_audit`, `core_auditchecklistitem`, `core_auditfinding`, `core_auditactionplan` | Calidad (3 internos, uno inactivo desde 2024) + 3 externos (inactivos) |
| **Editor** | Ver todo + crear y modificar documentos, procesos, activos, tratamientos de riesgo, incidentes, consentimientos, ARCO-P y planes de acción | Dueños de proceso, OTI y sus unidades, analista de la OPDP, oficial por encargo |
| **Lector** | Solo ver | Alta dirección, Director General de Administración, Secretario General, Asesoría Jurídica, Planeamiento |

**Reglas:**
- Contraseña `!`, que en Django es una **contraseña inutilizable**: nadie puede iniciar sesión.
- Correos `usuario@unsa-simulada.example`.
- Los nombres llevan «Ficticio/a» o «Simulado/a» (C7). Se conservan los dos nombres que ya usaba SIM-PIMS-03: Rosa Ficticia Mamani y Carlos Simulado Huamán.
- `auth_user_groups` y `core_userprofile` guardan el **estado vigente a 2026-12**. Los cargos anteriores están en las columnas `cargo_2019_2021`, `rol_pims`, `desde` y `hasta` del CSV. El paso D las usa para poner en cada auditoría el nombre de quien ocupaba el cargo ese año (por ejemplo, en `lead_auditor` y `responsible`).
- Los usuarios que ya no están (por ejemplo, el rector de la gestión 2019–2021 o la auditora 2019–2023) quedan con `is_active = false`. No se borran, porque los registros históricos los citan.

## 6. Procesos del alcance (`core_process`)

Fuente: `BD-PIMS-UNSA_semilla_procesos.csv`. Son 11 procesos: 2 estratégicos, 7 operativos y 2 de soporte, con el nombre de unidad del organigrama 2022.

| Código | Proceso | Unidad |
|---|---|---|
| PR-E01 | Gestión del PIMS | OPDP (antes OUIS y Secretaría General) |
| PR-E02 | Auditoría interna y mejora continua | Unidad de Acreditación y Mejora Continua |
| PR-O01 a PR-O07 | Admisión · Matrícula y registro académico · Bienestar y salud · Egresados · Investigación · Trámite y ARCO-P · Enseñanza de idiomas (Centro de Idiomas: la UNSA actúa como **encargada**, Tabla A.2) | Las del §3 |
| PR-S01 / PR-S02 | Gestión del personal · TI y seguridad | Recursos Humanos · OTI |

## 7. Ajustes que el paso D debe hacer a los documentos SIM-PIMS de 2026

Los documentos de 2026 se redactaron antes de este modelo. Al regenerarlos con versión (`_v3.1_2026`) hay que corregir lo siguiente **sin eliminar los vacíos sembrados de la clave**:

| Documento | Dice | Debe decir |
|---|---|---|
| SIM-PIMS-03 y otros | «OUIS» (en 2026) | OTI. El vacío A-01 («12 de 25 trabajadores…») se mantiene, solo cambia la sigla. |
| SIM-PIMS-03 | CPSI presidido por el «Vicerrector administrativo» | Director General de Administración. La UNSA solo tiene vicerrectores académico y de investigación (Estatuto art. 156). |
| SIM-PIMS-03 | Dueños: «Registro Académico», «Biblioteca», «Bolsa de Trabajo» | Dirección de Servicios Académicos y Unidad de Desarrollo Estudiantil, del Egresado y Graduado. «Biblioteca» no figura en el organigrama 2022, así que se quita. |
| SIM-PIMS-03 | Versión 1.0, aprobada en 2026-03 | Versión **3.1**: actualización 2026 del documento creado en 2019 (1.0), con historial. |
| SIM-PIMS-03 | Roles de la plataforma «Administrador» (OPDP) y «Editor» | Sin cambio (coinciden con §5) |

## 8. Pendiente de verificar

| Punto | Cómo |
|---|---|
| Plazo de designación del oficial de datos personales para entidades públicas (D.S. 016-2024-JUS) | Texto oficial en El Peruano o en la ANPD |
| Oficial de datos personales en el reglamento de la Ley de Gobierno Digital (D.S. 029-2021-PCM) | Texto oficial |
| Correspondencia de «Formación Académica» (2019) con «Servicios Académicos» (2022) | Estatuto vigente o ROF 2022 |
