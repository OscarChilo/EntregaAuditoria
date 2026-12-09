# Cuadros de evaluación y tratamiento de riesgos de privacidad — periodo 2026

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, correos y cifras son ficticios.

| Campo | Valor |
|---|---|
| Código | SIM-PIMS-29 |
| Versión | 3.1 |
| Fecha de aprobación | 2026-06-30 |
| Elaborado por | Oficina de Protección de Datos Personales (OPDP) |
| Aprobado por | Jefa de la OPDP |
| Clasificación | Uso interno |

## 1. Propósito

Registrar la evaluación (apéndice 1) y el tratamiento (apéndice 2) de los riesgos de privacidad del periodo 2026, según la metodología SIM-PIMS-04 y la cláusula 6.1.2, 6.1.3, 8.2 y 8.3 de ISO/IEC 27701:2025. Periodo de evaluación: abril a junio de 2026 (cierre 2026-06-30).

## 2. Resumen

24 riesgos: 2 extremos, 4 altos, 12 medios y 6 bajos. La aceptación del riesgo residual por los dueños de riesgo está pendiente (ver SIM-PIMS-05 v3.1).

## 3. Cuadro de evaluación de riesgos

Escala de 1 a 4 para la consecuencia y la probabilidad; nivel = consecuencia × probabilidad (SIM-PIMS-04 §4).

| N.° | Activo | Amenaza | Vulnerabilidad | Dueño del riesgo | Consecuencia | Probabilidad | Nivel | Controles existentes |
|---|---|---|---|---|---|---|---|---|
| R-01 | ACT-INF-002 Sistema académico (matrícula y registro) | Robo de credenciales por phishing | Autenticación solo con contraseña | Director de Servicios Académicos | 3 | 4 | Extremo (12) | Bloqueo por intentos fallidos |
| R-02 | ACT-INF-003 Historias clínicas y fichas socioeconómicas | Acceso indebido o pérdida de fichas | Fichas en papel en estantes abiertos | Jefa de la Unidad de Salud y Psicopedagogía | 3 | 4 | Extremo (12) | Acceso a la oficina con llave |
| R-03 | ACT-SRV-001 Plataforma de aulas virtuales en la nube | Tratamiento por el proveedor sin obligaciones contractuales | Contrato de encargo no firmado | Director de Servicios Académicos | 3 | 3 | Alto (9) | Términos de servicio del proveedor |
| R-04 | ACT-INF-005 Base de egresados y bolsa de trabajo | Conservación más allá de lo necesario | Sin plazo de conservación definido | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 4 | 2 | Alto (8) | Ninguno |
| R-05 | ACT-INF-002 Sistema académico (matrícula y registro) | Interceptación o envío equivocado | Listas enviadas como adjuntos sin cifrar | Decanos | 2 | 4 | Alto (8) | Correo institucional con TLS |
| R-06 | ACT-INF-001 Base de datos de postulantes | Divulgación excesiva | Plantilla de resultados con DNI completo | Directora de Admisión | 3 | 3 | Alto (9) | Revisión de la Dirección de Admisión |
| R-07 | ACT-INF-002 Sistema académico (matrícula y registro) | Error humano | Rectificaciones sin doble revisión | Director de Servicios Académicos | 2 | 2 | Medio (4) | Sustento documental obligatorio |
| R-08 | ACT-INF-002 Sistema académico (matrícula y registro) | Falla de infraestructura | Servidor único en el periodo de matrícula | Jefe de la OTI | 3 | 2 | Medio (6) | Respaldo diario |
| R-09 | ACT-INF-004 Legajos y planillas del personal | Uso indebido de privilegios | Perfiles de soporte con acceso amplio | Jefe de la Unidad de Recursos Humanos | 3 | 2 | Medio (6) | Registro de accesos |
| R-10 | ACT-INF-002 Sistema académico (matrícula y registro) | Incumplimiento de plazo | Derivación manual al dueño del proceso | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | 2 | 2 | Medio (4) | Alerta a 3 días hábiles del vencimiento |
| R-11 | ACT-INF-003 Historias clínicas y fichas socioeconómicas | Robo o pérdida del soporte | Copias sin cifrado | Jefe de la OTI | 4 | 1 | Medio (4) | Custodia en el centro de datos |
| R-12 | ACT-INF-005 Base de egresados y bolsa de trabajo | Uso para finalidad no informada | Encuestas fuera del aviso | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2 | 2 | Medio (4) | Revisión del aviso por la OPDP |
| R-13 | ACT-INF-007 Registro de proyectos y participantes de investigación | Comunicación a terceros sin base | Ausencia de acuerdos en proyectos conjuntos | Director de Investigación | 3 | 2 | Medio (6) | Acuerdo de corresponsabilidad COR-01 |
| R-14 | ACT-INF-006 Notas de exámenes por convenio (Centro de Idiomas) | Tratamiento fuera de instrucciones | Personal rotativo del Centro de Idiomas | Director del Centro de Idiomas | 3 | 1 | Bajo (3) | Instrucciones anexas al convenio |
| R-15 | ACT-SRV-002 Correo institucional en la nube | Phishing | Usuarios sin práctica para reconocerlo | Jefe de la OTI | 2 | 3 | Medio (6) | Doble factor y filtro antispam |
| R-16 | ACT-INF-001 Base de datos de postulantes | Divulgación accidental | Impresoras compartidas sin liberación segura | Directora de Admisión | 2 | 2 | Medio (4) | Indicaciones verbales |
| R-17 | ACT-INF-004 Legajos y planillas del personal | Divulgación indebida | Pedidos informales de autoridades | Jefa de la Oficina de Asesoría Jurídica | 3 | 1 | Bajo (3) | Revisión por Asesoría Jurídica |
| R-18 | ACT-INF-002 Sistema académico (matrícula y registro) | Acceso a copias olvidadas | Exportaciones guardadas en carpetas de trabajo | Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones | 2 | 2 | Medio (4) | Purga mensual de temporales |
| R-19 | ACT-INF-001 Base de datos de postulantes | Pérdida física | Traslado de cajas sin inventario | Directora de Admisión | 2 | 1 | Bajo (2) | Acta de entrega al archivo |
| R-20 | ACT-INF-002 Sistema académico (matrícula y registro) | Acceso de personas sin vínculo | Baja de cuentas no automatizada | Jefe de la Unidad de Recursos Humanos | 3 | 2 | Medio (6) | Comunicación de ceses por RR. HH. |
| R-21 | ACT-INF-005 Base de egresados y bolsa de trabajo | Inexactitud | Datos no actualizados por los egresados | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 1 | 2 | Bajo (2) | Recordatorio anual de actualización |
| R-22 | ACT-SRV-002 Correo institucional en la nube | Indisponibilidad del proveedor | Dependencia de un único servicio | Jefe de la OTI | 2 | 2 | Medio (4) | Acuerdo de nivel de servicio |
| R-23 | ACT-INF-005 Base de egresados y bolsa de trabajo | Reclamo ante la autoridad | Avisos revisados solo una vez al año | Jefa de la OPDP | 3 | 1 | Bajo (3) | Matriz de avisos SIM-PIMS-24 |
| R-24 | ACT-INF-007 Registro de proyectos y participantes de investigación | Pérdida o robo de equipo | Portátiles sin cifrado de disco | Director de Investigación | 3 | 1 | Bajo (3) | Inventario de equipos |

## 4. Cuadro de tratamiento de riesgos

| Riesgo | Nivel antes | Opción | Controles | Responsable | Plazo | Avance / estado | Nivel residual esperado |
|---|---|---|---|---|---|---|---|
| R-01 Acceso no autorizado al sistema académico por credenciales robadas | Extremo (12) | Mitigar | A.3.8, A.3.23 (doble factor) | Jefe de la OTI | 2026-09-30 | En tratamiento (avance en SIM-PIMS-05) | Medio |
| R-02 Fichas socioeconómicas en papel sin resguardo en Bienestar | Extremo (12) | Mitigar | A.3.14, A.1.4.9 | Jefa de la Unidad de Salud y Psicopedagogía | 2026-12-15 | En tratamiento (avance en SIM-PIMS-05) | Alto |
| R-03 Proveedor de la plataforma de aulas virtuales sin contrato de encargo | Alto (9) | Mitigar | A.1.2.7, A.3.10 | Asesoría Jurídica | 2026-11-30 | En tratamiento (avance en SIM-PIMS-05) | Alto |
| R-04 Conservación indefinida de datos de la bolsa de trabajo | Alto (8) | Mitigar | A.1.4.8, A.1.4.6 | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | 2026-12-31 | En tratamiento (avance en SIM-PIMS-05) | Alto |
| R-05 Envío de listas de notas por correo sin cifrar | Alto (8) | Mitigar | A.1.4.10, A.3.26 | Jefe de la OTI | 2026-10-31 | En tratamiento (avance en SIM-PIMS-05) | Medio |
| R-06 Publicación de resultados de admisión con DNI completo | Alto (9) | Mitigar | A.1.4.2, A.1.4.3 | Directora de Admisión | 2026-08-31 | En tratamiento (avance en SIM-PIMS-05) | Medio |
| R-07 Error en la rectificación de datos de un estudiante | Medio (4) | Aceptar con seguimiento | Controles existentes | Director de Servicios Académicos | — | — | Medio |
| R-08 Caída del sistema académico durante la matrícula | Medio (6) | Aceptar con seguimiento | Controles existentes | Jefe de la OTI | — | — | Medio |
| R-09 Acceso del personal de soporte a datos de planillas sin necesidad | Medio (6) | Aceptar con seguimiento | Controles existentes | Jefe de la Unidad de Recursos Humanos | — | — | Medio |
| R-10 Respuesta tardía a solicitudes ARCO-P | Medio (4) | Aceptar con seguimiento | Controles existentes | Jefa de la Unidad de Trámite Documentario y Atención al Usuario | — | — | Medio |
| R-11 Copia de seguridad sin cifrar del sistema de bienestar | Medio (4) | Aceptar con seguimiento | Controles existentes | Jefe de la OTI | — | — | Medio |
| R-12 Uso de datos de egresados para encuestas sin aviso | Medio (4) | Aceptar con seguimiento | Controles existentes | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | — | — | Medio |
| R-13 Datos de participantes compartidos con coinvestigadores sin acuerdo | Medio (6) | Aceptar con seguimiento | Controles existentes | Director de Investigación | — | — | Medio |
| R-14 Exámenes por convenio tratados fuera de las instrucciones de la institución | Bajo (3) | Aceptar con seguimiento | Controles existentes | Director del Centro de Idiomas | — | — | Bajo |
| R-15 Phishing dirigido a cuentas del correo institucional | Medio (6) | Aceptar con seguimiento | Controles existentes | Jefe de la OTI | — | — | Medio |
| R-16 Documentos con datos personales olvidados en impresoras compartidas | Medio (4) | Aceptar con seguimiento | Controles existentes | Directora de Admisión | — | — | Medio |
| R-17 Divulgación de datos a una autoridad sin requerimiento válido | Bajo (3) | Aceptar con seguimiento | Controles existentes | Jefa de la Oficina de Asesoría Jurídica | — | — | Bajo |
| R-18 Archivos temporales de exportaciones no eliminados | Medio (4) | Aceptar con seguimiento | Controles existentes | Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones | — | — | Medio |
| R-19 Pérdida de expedientes físicos de admisión en el traslado al archivo | Bajo (2) | Aceptar con seguimiento | Controles existentes | Directora de Admisión | — | — | Bajo |
| R-20 Cuentas de exempleados no dadas de baja | Medio (6) | Aceptar con seguimiento | Controles existentes | Jefe de la Unidad de Recursos Humanos | — | — | Medio |
| R-21 Datos de contacto de egresados desactualizados | Bajo (2) | Aceptar con seguimiento | Controles existentes | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | — | — | Bajo |
| R-22 Interrupción del servicio de correo en la nube | Medio (4) | Aceptar con seguimiento | Controles existentes | Jefe de la OTI | — | — | Medio |
| R-23 Reclamo de un titular ante la autoridad por un aviso incompleto | Bajo (3) | Aceptar con seguimiento | Controles existentes | Jefa de la OPDP | — | — | Bajo |
| R-24 Pérdida de un equipo portátil con datos de investigación | Bajo (3) | Aceptar con seguimiento | Controles existentes | Director de Investigación | — | — | Bajo |

## 5. Aprobación

Cuadros elaborados por la OPDP con los dueños de proceso en la sesión de calibración del 2026-06-30 y presentados al CPSI.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2019-08-30 | Periodo 2019 (primera evaluación). |
| 1.1 | 2020-06-30 | Periodo 2020. |
| 1.2 | 2021-06-30 | Periodo 2021. |
| 2.0 | 2022-06-30 | Periodo 2022. |
| 2.1 | 2023-06-30 | Periodo 2023. |
| 2.2 | 2024-06-28 | Periodo 2024. |
| 3.0 | 2025-06-30 | Periodo 2025. |
| 3.1 | 2026-06-30 | Periodo 2026 con todos los riesgos del periodo (24). Adecuación a ISO/IEC 27701:2025. |
