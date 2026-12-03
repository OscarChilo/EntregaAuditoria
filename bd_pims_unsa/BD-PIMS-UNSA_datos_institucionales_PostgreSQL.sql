-- =============================================================================
-- BD-PIMS-UNSA — Datos institucionales (paso C): roles, usuarios sintéticos, perfiles y procesos.
-- DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA. Personas, cargos y fechas son ficticios.
-- Generado por generar_BD-PIMS-UNSA_datos_institucionales.py. No editar a mano.
-- Cargar después de BD-PIMS-UNSA_esquema_y_semillas_PostgreSQL.sql.
-- =============================================================================
\set ON_ERROR_STOP on
BEGIN;

-- Roles (auth_group + core_roleprofile)
INSERT INTO pims_unsa.auth_group (id, name) VALUES (1, 'Administrador');
INSERT INTO pims_unsa.core_roleprofile (id, description, is_system, group_id) VALUES (1, 'Coordina el PIMS en la plataforma: gestiona usuarios, roles y todos los módulos. Lo ejerce la OPDP desde 2025-04.', true, 1);
INSERT INTO pims_unsa.auth_group_permissions (group_id, permission_id)
SELECT 1, p.id FROM pims_unsa.auth_permission p
JOIN pims_unsa.django_content_type c ON c.id = p.content_type_id
WHERE c.app_label = 'core';
INSERT INTO pims_unsa.auth_group (id, name) VALUES (2, 'Auditor');
INSERT INTO pims_unsa.core_roleprofile (id, description, is_system, group_id) VALUES (2, 'Equipo auditor del PIMS (Oficina de Gestión de la Calidad y auditores externos): consulta todos los módulos y registra auditorías, listas de verificación, hallazgos y planes de acción.', true, 2);
INSERT INTO pims_unsa.auth_group_permissions (group_id, permission_id)
SELECT 2, p.id FROM pims_unsa.auth_permission p
JOIN pims_unsa.django_content_type c ON c.id = p.content_type_id
WHERE c.app_label = 'core' AND (p.codename LIKE 'view\_%' OR p.codename IN ('add_audit', 'change_audit', 'add_auditchecklistitem', 'change_auditchecklistitem', 'add_auditfinding', 'change_auditfinding', 'add_auditactionplan', 'change_auditactionplan'));
INSERT INTO pims_unsa.auth_group (id, name) VALUES (3, 'Editor');
INSERT INTO pims_unsa.core_roleprofile (id, description, is_system, group_id) VALUES (3, 'Dueños de proceso y unidades técnicas: consultan todo y mantienen los registros de su proceso (documentos, activos, tratamientos, incidentes, consentimientos, ARCO-P y planes de acción).', true, 3);
INSERT INTO pims_unsa.auth_group_permissions (group_id, permission_id)
SELECT 3, p.id FROM pims_unsa.auth_permission p
JOIN pims_unsa.django_content_type c ON c.id = p.content_type_id
WHERE c.app_label = 'core' AND (p.codename LIKE 'view\_%' OR p.codename IN ('add_document', 'change_document', 'add_documentversion', 'change_documentversion', 'add_process', 'change_process', 'add_asset', 'change_asset', 'add_risktreatment', 'change_risktreatment', 'add_risktreatmentactivity', 'change_risktreatmentactivity', 'add_auditactionplan', 'change_auditactionplan', 'add_incident', 'change_incident', 'add_incidentaction', 'change_incidentaction', 'add_consent', 'change_consent', 'add_arcorequest', 'change_arcorequest'));
INSERT INTO pims_unsa.auth_group (id, name) VALUES (4, 'Lector');
INSERT INTO pims_unsa.core_roleprofile (id, description, is_system, group_id) VALUES (4, 'Alta dirección, asesoría legal y planeamiento: solo consulta.', true, 4);
INSERT INTO pims_unsa.auth_group_permissions (group_id, permission_id)
SELECT 4, p.id FROM pims_unsa.auth_permission p
JOIN pims_unsa.django_content_type c ON c.id = p.content_type_id
WHERE c.app_label = 'core' AND p.codename LIKE 'view\_%';

-- Usuarios sintéticos (contraseña inutilizable «!»), rol vigente y perfil
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (1, '!', NULL, false, 'csimulado.huaman', 'Carlos', 'Simulado Huamán', 'csimulado.huaman@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (1, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (1, 'Oficina de Tecnologías de la Información (OTI)', 'Jefe de la OTI', 1, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (2, '!', NULL, false, 'lficticia.quispe', 'Lucía', 'Ficticia Quispe', 'lficticia.quispe@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (2, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (2, 'Unidad de Trámite Documentario y Atención al Usuario', 'Jefa de la Unidad de Trámite Documentario y Atención al Usuario', 2, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (3, '!', NULL, false, 'rficticia.mamani', 'Rosa', 'Ficticia Mamani', 'rficticia.mamani@unsa-simulada.example', false, true, '2025-04-01 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (3, 1);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (3, 'Oficina de Protección de Datos Personales (OPDP)', 'Jefa de la OPDP (Oficial de Datos Personales)', 3, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (4, '!', NULL, false, 'jsimulado.condori', 'Jorge', 'Simulado Condori', 'jsimulado.condori@unsa-simulada.example', false, true, '2025-06-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (4, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (4, 'Oficina de Protección de Datos Personales (OPDP)', 'Analista de protección de datos personales', 4, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (5, '!', NULL, false, 'asimulada.torres', 'Ana', 'Simulada Torres', 'asimulada.torres@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (5, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (5, 'Oficina de Gestión de la Calidad', 'Jefa de la Oficina de Gestión de la Calidad', 5, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (6, '!', NULL, false, 'mficticio.flores', 'Miguel', 'Ficticio Flores', 'mficticio.flores@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (6, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (6, 'Unidad de Acreditación y Mejora Continua', 'Auditor interno líder', 6, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (7, '!', NULL, false, 'psimulada.vargas', 'Patricia', 'Simulada Vargas', 'psimulada.vargas@unsa-simulada.example', false, false, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (7, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (7, 'Unidad de Acreditación y Mejora Continua', 'Auditora interna', 7, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (8, '!', NULL, false, 'dficticio.rojas', 'Diego', 'Ficticio Rojas', 'dficticio.rojas@unsa-simulada.example', false, true, '2024-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (8, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (8, 'Unidad de Acreditación y Mejora Continua', 'Auditor interno', 8, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (9, '!', NULL, false, 'eficticia.apaza', 'Elena', 'Ficticia Apaza', 'eficticia.apaza@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (9, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (9, 'Oficina de Asesoría Jurídica', 'Jefa de la Oficina de Asesoría Jurídica', 9, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (10, '!', NULL, false, 'rsimulado.chavez', 'Raúl', 'Simulado Chávez', 'rsimulado.chavez@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (10, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (10, 'Secretaría General', 'Secretario General', 10, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (11, '!', NULL, false, 'vficticio.paredes', 'Víctor', 'Ficticio Paredes', 'vficticio.paredes@unsa-simulada.example', false, false, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (11, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (11, 'Rectorado', 'Rector', 11, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (12, '!', NULL, false, 'msimulada.cornejo', 'Mariela', 'Simulada Cornejo', 'msimulada.cornejo@unsa-simulada.example', false, true, '2021-07-01 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (12, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (12, 'Rectorado', 'Rectora', 12, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (13, '!', NULL, false, 'hficticio.salas', 'Hugo', 'Ficticio Salas', 'hficticio.salas@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (13, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (13, 'Vicerrectorado Académico', 'Vicerrector Académico', 13, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (14, '!', NULL, false, 'sficticia.medina', 'Silvia', 'Ficticia Medina', 'sficticia.medina@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (14, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (14, 'Vicerrectorado de Investigación', 'Vicerrectora de Investigación', 14, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (15, '!', NULL, false, 'osimulado.benavente', 'Óscar', 'Simulado Benavente', 'osimulado.benavente@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (15, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (15, 'Dirección General de Administración', 'Director General de Administración', 15, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (16, '!', NULL, false, 'tficticia.zegarra', 'Teresa', 'Ficticia Zegarra', 'tficticia.zegarra@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (16, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (16, 'Dirección de Admisión', 'Directora de Admisión', 16, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (17, '!', NULL, false, 'fsimulado.linares', 'Fernando', 'Simulado Linares', 'fsimulado.linares@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (17, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (17, 'Dirección de Servicios Académicos', 'Director de Servicios Académicos', 17, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (18, '!', NULL, false, 'gficticia.pinto', 'Gloria', 'Ficticia Pinto', 'gficticia.pinto@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (18, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (18, 'Unidad de Salud y Psicopedagogía', 'Jefa de la Unidad de Salud y Psicopedagogía', 18, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (19, '!', NULL, false, 'jsimulado.ccama', 'Julio', 'Simulado Ccama', 'jsimulado.ccama@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (19, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (19, 'Unidad de Recursos Humanos', 'Jefe de la Unidad de Recursos Humanos', 19, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (20, '!', NULL, false, 'cficticia.neyra', 'Carmen', 'Ficticia Neyra', 'cficticia.neyra@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (20, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (20, 'Unidad de Desarrollo Estudiantil, del Egresado y Graduado', 'Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado', 20, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (21, '!', NULL, false, 'aficticio.gamarra', 'Alberto', 'Ficticio Gamarra', 'aficticio.gamarra@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (21, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (21, 'Dirección de Investigación', 'Director de Investigación', 21, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (22, '!', NULL, false, 'nsimulada.delgado', 'Nora', 'Simulada Delgado', 'nsimulada.delgado@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (22, 4);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (22, 'Oficina de Planeamiento, Presupuesto y Modernización', 'Jefa de la Oficina de Planeamiento, Presupuesto y Modernización', 22, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (23, '!', NULL, false, 'isimulado.mendoza', 'Iván', 'Simulado Mendoza', 'isimulado.mendoza@unsa-simulada.example', false, true, '2022-07-01 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (23, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (23, 'Unidad de Infraestructura Tecnológica y Soporte Técnico', 'Jefe de la Unidad de Infraestructura Tecnológica y Soporte Técnico', 23, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (24, '!', NULL, false, 'kficticia.ramos', 'Karina', 'Ficticia Ramos', 'kficticia.ramos@unsa-simulada.example', false, true, '2022-07-01 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (24, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (24, 'Unidad de Sistemas de Información, Redes y Telecomunicaciones', 'Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones', 24, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (25, '!', NULL, false, 'auditor.externo.2019', 'Auditor externo', 'Ciclo 1 (simulado)', 'auditor.externo.2019@unsa-simulada.example', false, false, '2019-11-04 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (25, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (25, 'Organismo de certificación (simulado)', 'Auditor líder del organismo de certificación (simulado)', 25, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (26, '!', NULL, false, 'auditor.externo.2022', 'Auditor externo', 'Ciclo 2 (simulado)', 'auditor.externo.2022@unsa-simulada.example', false, false, '2022-11-07 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (26, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (26, 'Organismo de certificación (simulado)', 'Auditor líder del organismo de certificación (simulado)', 26, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (27, '!', NULL, false, 'auditor.externo.2025', 'Auditor externo', 'Ciclo 3 (simulado)', 'auditor.externo.2025@unsa-simulada.example', false, false, '2025-11-03 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (27, 2);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (27, 'Organismo de certificación (simulado)', 'Auditor líder del organismo de certificación (simulado)', 27, false, false);
INSERT INTO pims_unsa.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) VALUES (28, '!', NULL, false, 'wficticio.huanca', 'Walter', 'Ficticio Huanca', 'wficticio.huanca@unsa-simulada.example', false, true, '2019-01-02 08:00:00-05');
INSERT INTO pims_unsa.auth_user_groups (user_id, group_id) VALUES (28, 3);
INSERT INTO pims_unsa.core_userprofile (id, area, "position", user_id, is_platform_admin, must_change_password) VALUES (28, 'Unidad de Centros de Producción de Bienes y/o Servicios', 'Director del Centro de Idiomas', 28, false, false);

-- Procesos del alcance del PIMS (nombres de unidad del organigrama 2022)
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (1, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-E01', 'Gestión del PIMS', 'E', 'Oficina de Protección de Datos Personales (OPDP)', 'Jefa de la OPDP (Oficial de Datos Personales)', 'Planificar, operar y mejorar el sistema de gestión de la información de privacidad (ISO/IEC 27701 cl. 4–10). Hasta 2022-06 lo coordinó la OUIS; de 2022-07 a 2025-03, el oficial de datos personales por encargo (Secretaría General).', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (2, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-E02', 'Auditoría interna y mejora continua', 'E', 'Unidad de Acreditación y Mejora Continua', 'Jefa de la Oficina de Gestión de la Calidad', 'Ejecutar el programa de auditoría del PIMS (cl. 9.2; ISO 19011) con independencia de los procesos auditados y dar seguimiento a las acciones correctivas (cl. 10.2).', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (3, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O01', 'Admisión', 'O', 'Dirección de Admisión', 'Directora de Admisión', 'Seleccionar a los postulantes y registrar sus datos personales con el consentimiento y la finalidad informados.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (4, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O02', 'Matrícula y registro académico', 'O', 'Dirección de Servicios Académicos', 'Director de Servicios Académicos', 'Matricular a los estudiantes y mantener su historial académico íntegro y confidencial.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (5, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O03', 'Bienestar y salud universitaria', 'O', 'Unidad de Salud y Psicopedagogía', 'Jefa de la Unidad de Salud y Psicopedagogía', 'Brindar atención médica, psicológica y social a los estudiantes; trata datos sensibles de salud.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (6, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O04', 'Seguimiento de egresados', 'O', 'Unidad de Desarrollo Estudiantil, del Egresado y Graduado', 'Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado', 'Mantener el contacto con los egresados y graduados para la bolsa de trabajo y la acreditación.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (7, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O05', 'Gestión de la investigación', 'O', 'Dirección de Investigación', 'Director de Investigación', 'Registrar proyectos e investigadores y tratar los datos de los participantes de las investigaciones.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (8, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O06', 'Trámite documentario y atención de solicitudes ARCO-P', 'O', 'Unidad de Trámite Documentario y Atención al Usuario', 'Jefa de la Unidad de Trámite Documentario y Atención al Usuario', 'Recibir y atender los trámites y las solicitudes de los titulares de datos personales en los plazos legales.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (9, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-S01', 'Gestión del personal', 'S', 'Unidad de Recursos Humanos', 'Jefe de la Unidad de Recursos Humanos', 'Administrar los legajos, la planilla y la capacitación del personal docente y administrativo.', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (10, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-S02', 'Gestión de tecnologías de la información y seguridad', 'S', 'Oficina de Tecnologías de la Información (OTI)', 'Jefe de la OTI', 'Operar la infraestructura y los sistemas de información, gestionar los incidentes y aplicar los controles de seguridad (Anexo A, Tabla A.3).', 'A', 1, NULL, NULL);
INSERT INTO pims_unsa.core_process (id, created_at, updated_at, is_deleted, deleted_at, code, name, type, area, responsible, objective, status, created_by_id, deleted_by_id, updated_by_id) VALUES (11, '2019-03-01 09:00:00-05', '2019-03-01 09:00:00-05', false, NULL, 'PR-O07', 'Enseñanza de idiomas (Centro de Idiomas)', 'O', 'Unidad de Centros de Producción de Bienes y/o Servicios', 'Director del Centro de Idiomas', 'Dictar cursos de idiomas, incluidos los que se brindan a instituciones en convenio, para las que la UNSA trata datos como encargada (ISO/IEC 27701 Anexo A, Tabla A.2).', 'A', 1, NULL, NULL);

-- Secuencias
SELECT setval(pg_get_serial_sequence('pims_unsa.auth_group', 'id'), (SELECT max(id) FROM pims_unsa.auth_group));
SELECT setval(pg_get_serial_sequence('pims_unsa.core_roleprofile', 'id'), (SELECT max(id) FROM pims_unsa.core_roleprofile));
SELECT setval(pg_get_serial_sequence('pims_unsa.auth_user', 'id'), (SELECT max(id) FROM pims_unsa.auth_user));
SELECT setval(pg_get_serial_sequence('pims_unsa.auth_user_groups', 'id'), (SELECT max(id) FROM pims_unsa.auth_user_groups));
SELECT setval(pg_get_serial_sequence('pims_unsa.core_userprofile', 'id'), (SELECT max(id) FROM pims_unsa.core_userprofile));
SELECT setval(pg_get_serial_sequence('pims_unsa.auth_group_permissions', 'id'), (SELECT max(id) FROM pims_unsa.auth_group_permissions));
SELECT setval(pg_get_serial_sequence('pims_unsa.core_process', 'id'), (SELECT max(id) FROM pims_unsa.core_process));
COMMIT;
