# Pruebas sobre registros — AUD-2026-001

Preparadas sin IA por `agente/registros.py` a partir de la BD-PIMS-UNSA. Solo códigos, fechas, cargos y conteos: ningún dato personal de los titulares.

# RG-01 Prueba sobre registros: consentimientos con evidencia del otorgamiento

| Campo | Valor |
|---|---|
| Código | RG-01 |
| Fuente | BD-PIMS-UNSA · core_consent |
| Registro equivalente | SIM-PIMS-21 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.2.4, A.1.2.5 |

**Consulta (regla fija, sin IA):** consentimientos vigentes (estado O) otorgados hasta el corte; se verifica que registren tipo de evidencia (archivo firmado o constancia en línea).

**Población:** 51 consentimientos vigentes de 54 registrados (100 % revisado, no es muestra).

**Resultado:** 4 excepción(es): C-017, C-020, C-022, C-024

## Consentimientos vigentes por finalidad

| Categoría de finalidad | Vigentes | Sin evidencia |
|---|---|---|
| Empleabilidad | 12 | 0 |
| Investigación | 10 | 0 |
| Salud mental | 4 | 0 |
| Salud y socioeconómicos | 25 | 4 |

## Excepciones: consentimientos vigentes sin evidencia del otorgamiento

| Consentimiento | Categoría | Base | Aviso | Otorgado | Método | Evidencia | Observación del registro |
|---|---|---|---|---|---|---|---|
| C-017 | Salud y socioeconómicos | Consentimiento expreso por escrito | AV-03 v3.0 | 2026-03-11 | Presencial | — | Registrado por teléfono; el formulario firmado no se adjuntó |
| C-020 | Salud y socioeconómicos | Consentimiento expreso por escrito | AV-03 v3.0 | 2026-05-20 | Presencial | — | Registrado por teléfono; el formulario firmado no se adjuntó |
| C-022 | Salud y socioeconómicos | Consentimiento expreso por escrito | AV-03 v3.0 | 2026-06-04 | Presencial | — | Registrado por teléfono; el formulario firmado no se adjuntó |
| C-024 | Salud y socioeconómicos | Consentimiento expreso por escrito | AV-03 v3.0 | 2026-07-10 | Presencial | — | Registrado por teléfono; el formulario firmado no se adjuntó |

---

# RG-02 Prueba sobre registros: retiro del consentimiento

| Campo | Valor |
|---|---|
| Código | RG-02 |
| Fuente | BD-PIMS-UNSA · core_consent + core_consenthistory |
| Registro equivalente | SIM-PIMS-21 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.3.5 |

**Consulta (regla fija, sin IA):** consentimientos retirados hasta el corte; se verifica fecha, motivo y evento de retiro en el historial.

**Población:** 3 retiros (100 % revisado).

**Resultado:** Sin excepciones en la población revisada

## Retiros de consentimiento

| Consentimiento | Categoría | Fecha de retiro | Motivo registrado | Evento en el historial | Completo |
|---|---|---|---|---|---|
| C-030 | Empleabilidad | 2025-05-05 | Retiro solicitado por el titular desde el portal | Sí | Sí |
| C-035 | Empleabilidad | 2026-05-20 | Retiro solicitado por el titular desde el portal | Sí | Sí |
| C-040 | Empleabilidad | 2026-10-13 | Retiro solicitado por el titular desde el portal | Sí | Sí |

---

# RG-03 Prueba sobre registros: evaluaciones de impacto (EIPD) por activo

| Campo | Valor |
|---|---|
| Código | RG-03 |
| Fuente | BD-PIMS-UNSA · core_personaldataimpactassessment + core_asset |
| Registro equivalente | SIM-PIMS-22 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.2.6 |

**Consulta (regla fija, sin IA):** cada activo de datos personales debe tener evaluación (fecha y conclusión) con riesgo residual aceptable y revisión no vencida al corte.

**Población:** 10 activos de datos personales (100 % revisado).

**Resultado:** 2 excepción(es): ACT-SRV-001, ACT-SRV-003

## Evaluación de impacto por activo de datos personales

| Activo | Tratamiento | Datos sensibles | Fecha de la evaluación | Riesgo residual aceptable | Conclusión | Próxima revisión | Excepción |
|---|---|---|---|---|---|---|---|
| ACT-INF-001 | Base de datos de postulantes | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-INF-002 | Sistema académico (matrícula y registro) | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-INF-003 | Historias clínicas y fichas socioeconómicas | Sí | 2025-06-16 | Sí | Riesgo residual medio, aceptado por el CPSI (primera evaluación 2020-09-15, HAL-2019-E02; actualizada en 2022 y 2025). | 2027-06-16 | — |
| ACT-INF-004 | Legajos y planillas del personal | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-INF-005 | Base de egresados y bolsa de trabajo | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-INF-006 | Notas de exámenes por convenio (Centro de Idiomas) | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-INF-007 | Registro de proyectos y participantes de investigación | No | 2025-06-16 | Sí | No requiere EIPD completa: tratamiento sin datos sensibles a gran escala ni decisiones automatizadas (evaluación de necesidad del 2025-06-16). | 2028-06-16 | — |
| ACT-SRV-001 | Plataforma de aulas virtuales en la nube | No | 2025-04-14 | No | Riesgo residual no aceptable hasta firmar el contrato de encargo con el proveedor nuevo (HAL-2025-001). | 2026-12-15 | riesgo residual no aceptable |
| ACT-SRV-002 | Correo institucional en la nube | No | 2025-02-28 | Sí | Riesgo residual bajo (anexo 2 de SIM-PIMS-04, HAL-2024-002). | 2027-02-28 | — |
| ACT-SRV-003 | Telepsicología (videoconsultas y fichas en línea) | Sí | — | — | — | — | sin evaluación |

Dato relacionado (core_consent): 4 consentimientos de la finalidad «Salud mental» registrados al corte.

---

# RG-04 Prueba sobre registros: inventario de activos frente al RAT

| Campo | Valor |
|---|---|
| Código | RG-04 |
| Fuente | BD-PIMS-UNSA · core_asset |
| Registro equivalente | SIM-PIMS-28 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.2.2, A.1.2.9 |

**Consulta (regla fija, sin IA):** cada activo de datos personales de la BD debe tener código RAT y figurar como fila en el registro de actividades de tratamiento de los documentos de evidencia; y al revés.

**Población:** 10 activos (100 % revisado) y 8 filas RAT en los documentos.

**Resultado:** 2 excepción(es): ACT-SRV-002, ACT-SRV-003

## Activos del inventario frente al registro de actividades de tratamiento (RAT)

| Activo | Tratamiento | Rol | Dueño (cargo) | Código RAT en la BD | Fila en los documentos | Alta en la BD |
|---|---|---|---|---|---|---|
| ACT-INF-001 | Base de datos de postulantes | Responsable | Directora de Admisión | RAT-01 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-002 | Sistema académico (matrícula y registro) | Responsable | Director de Servicios Académicos | RAT-02 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-003 | Historias clínicas y fichas socioeconómicas | Responsable | Jefa de la Unidad de Salud y Psicopedagogía | RAT-03 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-004 | Legajos y planillas del personal | Responsable | Jefe de la Unidad de Recursos Humanos | RAT-04 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-005 | Base de egresados y bolsa de trabajo | Responsable | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | RAT-06 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-006 | Notas de exámenes por convenio (Centro de Idiomas) | Encargado | Director del Centro de Idiomas | RAT-07 | SIM-PIMS-09 | 2019-03-01 |
| ACT-INF-007 | Registro de proyectos y participantes de investigación | Responsable | Director de Investigación | RAT-08 | SIM-PIMS-09 | 2022-08-15 |
| ACT-SRV-001 | Plataforma de aulas virtuales en la nube | Responsable | Director de Servicios Académicos | RAT-05 | SIM-PIMS-09 | 2020-04-13 |
| ACT-SRV-002 | Correo institucional en la nube | Responsable | Jefe de la OTI | — | No figura | 2024-03-04 |
| ACT-SRV-003 | Telepsicología (videoconsultas y fichas en línea) | Responsable | Jefa de la Unidad de Salud y Psicopedagogía | — | No figura | 2026-04-06 |

Filas RAT de los documentos sin activo en la BD: ninguna.

---

# RG-05 Prueba sobre registros: plazos de conservación y eliminación

| Campo | Valor |
|---|---|
| Código | RG-05 |
| Fuente | BD-PIMS-UNSA · core_asset |
| Registro equivalente | SIM-PIMS-28 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.4.8, A.1.4.9 |

**Consulta (regla fija, sin IA):** cada activo de datos personales debe registrar plazo de conservación y método de eliminación.

**Población:** 10 activos (100 % revisado).

**Resultado:** 1 excepción(es): ACT-INF-005

## Plazo de conservación y método de eliminación por activo

| Activo | Tratamiento | Plazo de conservación | Método de eliminación |
|---|---|---|---|
| ACT-INF-001 | Base de datos de postulantes | 5 años después del proceso | Borrado seguro de la base y destrucción certificada de expedientes |
| ACT-INF-002 | Sistema académico (matrícula y registro) | Permanente (historial académico, por obligación legal) | No se elimina (conservación permanente) |
| ACT-INF-003 | Historias clínicas y fichas socioeconómicas | 3 años después del egreso | Destrucción certificada (papel) y borrado seguro |
| ACT-INF-004 | Legajos y planillas del personal | 30 años (obligación previsional) | Destrucción certificada al vencer el plazo |
| ACT-INF-005 | Base de egresados y bolsa de trabajo | — | — |
| ACT-INF-006 | Notas de exámenes por convenio (Centro de Idiomas) | Según instrucciones del responsable (máximo 1 año) | Devolución a la institución y borrado |
| ACT-INF-007 | Registro de proyectos y participantes de investigación | 10 años después del cierre del proyecto | Anonimización y borrado de identificadores |
| ACT-SRV-001 | Plataforma de aulas virtuales en la nube | Hasta 1 año después del cierre del semestre | Borrado por el proveedor con constancia |
| ACT-SRV-002 | Correo institucional en la nube | Mientras dure el vínculo con la universidad + 1 año | Baja de la cuenta y borrado por el proveedor |
| ACT-SRV-003 | Telepsicología (videoconsultas y fichas en línea) | 3 años después del egreso | Borrado seguro |

---

# RG-06 Prueba sobre registros: base de las transferencias entre jurisdicciones

| Campo | Valor |
|---|---|
| Código | RG-06 |
| Fuente | BD-PIMS-UNSA · core_asset + core_personaldataoperation |
| Registro equivalente | SIM-PIMS-27 y SIM-PIMS-28 (exportaciones) |
| Corte | 2026-10-15 |
| Requisitos | A.1.5.2, A.1.5.3 |

**Consulta (regla fija, sin IA):** cada flujo transfronterizo (inventario) y cada operación transfronteriza (hasta el corte) debe tener país y base documentada; «Pendiente» cuenta como excepción.

**Población:** 2 flujos en 2 activos y 1 operaciones (100 % revisado).

**Resultado:** 2 excepción(es): ACT-SRV-001, OP-005

## Flujos transfronterizos declarados en el inventario

| Activo | Tratamiento | País | Destinatario | Base para la transferencia |
|---|---|---|---|---|
| ACT-SRV-001 | Plataforma de aulas virtuales en la nube | Estados Unidos (simulado) | Proveedor de la plataforma (encargado) | Pendiente de documentar |
| ACT-SRV-002 | Correo institucional en la nube | Estados Unidos (simulado) | Proveedor de correo (encargado) | Cláusulas contractuales del proveedor (contrato 2025-01) |

## Operaciones transfronterizas registradas

| Operación | Fecha | Destinatario | País | Base |
|---|---|---|---|---|
| OP-005 | 2025-02-03 | Proveedor nuevo de aulas virtuales (encargado) | Estados Unidos (simulado) | Pendiente de documentar |

---

# RG-07 Prueba sobre registros: registro de transferencias y divulgaciones

| Campo | Valor |
|---|---|
| Código | RG-07 |
| Fuente | BD-PIMS-UNSA · core_personaldataoperation |
| Registro equivalente | SIM-PIMS-27 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.5.4, A.1.5.5 |

**Consulta (regla fija, sin IA):** cada transferencia o divulgación hasta el corte debe registrar qué datos, a quién, cuándo, para qué y con qué base; las anulaciones deben tener motivo y apuntar a un registro existente (el registro no se borra).

**Población:** 12 operaciones (100 % revisado).

**Resultado:** Sin excepciones en la población revisada

## Transferencias y divulgaciones registradas

| Operación | Tipo | Fecha | Destinatario | Categorías de datos | Base | Responsable (cargo) | Anulación | Faltante |
|---|---|---|---|---|---|---|---|---|
| OP-001 | Transferencia nacional | 2023-07-14 | Superintendencia de educación universitaria | identificación, grado | Obligación legal | Director de Servicios Académicos | — | — |
| OP-002 | Transferencia nacional | 2024-07-12 | Superintendencia de educación universitaria | identificación, grado | Obligación legal | Director de Servicios Académicos | — | — |
| OP-003 | Divulgación jurídicamente vinculante | 2024-10-03 | Fiscalía (requerimiento simulado) | identificación, laborales | Mandato legal (requerimiento escrito) | Jefe de la Unidad de Recursos Humanos | — | — |
| OP-004 | Transferencia nacional | 2025-01-31 | Entidades previsionales y administración tributaria | identificación, remuneraciones | Obligación legal | Jefe de la Unidad de Recursos Humanos | — | — |
| OP-005 | Flujo transfronterizo | 2025-02-03 | Proveedor nuevo de aulas virtuales (encargado) | identificación, correo institucional, actividad en cursos | Pendiente de documentar | Jefe de la OTI | — | — |
| OP-006 | Transferencia nacional | 2025-07-11 | Superintendencia de educación universitaria | identificación, grado | Obligación legal | Director de Servicios Académicos | — | — |
| OP-007 | Transferencia nacional | 2026-01-30 | Entidades previsionales y administración tributaria | identificación, remuneraciones | Obligación legal | Jefe de la Unidad de Recursos Humanos | — | — |
| OP-008 | Divulgación a terceros | 2026-05-20 | Empresa empleadora simulada A | identificación, contacto, CV | Consentimiento del egresado | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | — | — |
| OP-009 | Divulgación a terceros | 2026-05-22 | Empresa empleadora simulada B | identificación, contacto, CV | Consentimiento del egresado | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | — | — |
| OP-010 | Anulación | 2026-05-23 | Empresa empleadora simulada B | CV | — | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | anula OP-009 | — |
| OP-011 | Devolución al responsable | 2026-06-30 | Institución en convenio simulada 1 | identificación, notas | Contrato con la institución | Director del Centro de Idiomas | — | — |
| OP-012 | Transferencia nacional | 2026-07-10 | Superintendencia de educación universitaria | identificación, grado | Obligación legal | Director de Servicios Académicos | — | — |

---

# RG-08 Prueba sobre registros: atención de solicitudes ARCO-P en plazo

| Campo | Valor |
|---|---|
| Código | RG-08 |
| Fuente | BD-PIMS-UNSA · core_arcorequest + core_arcohistory |
| Registro equivalente | SIM-PIMS-25 (exportación) |
| Corte | 2026-10-15 |
| Requisitos | A.1.3.7, A.1.3.9, A.1.3.10, 9.1 |

**Consulta (regla fija, sin IA):** solicitudes recibidas del 2026-01-01 al corte; días hábiles entre recepción y respuesta frente al plazo interno del procedimiento; las pendientes se miden hasta el corte. Se transcriben las notas de las respuestas de acceso para juzgar si se entregó copia (A.1.3.9).

**Población:** 32 solicitudes (100 % revisado); sin datos de los solicitantes.

**Resultado:** 1 excepción(es): ARCO-2026-0005

Plazo interno aplicado: 10 días hábiles (fuente: SIM-PIMS-10). Días hábiles: lunes a viernes sin feriados nacionales; el día de recepción no cuenta.

**Indicador recalculado:** 29 de 30 solicitudes atendidas en plazo (97 %). Fuera de plazo: ARCO-2026-0005. En proceso al corte: ARCO-2026-0031, ARCO-2026-0032.

## Solicitudes del periodo

| Caso | Derecho | Tratamiento | Recepción | Respuesta | Días hábiles | Estado al corte |
|---|---|---|---|---|---|---|
| ARCO-2026-0001 | Acceso | Admisión | 2026-01-10 | 2026-01-22 | 9 | Atendida en plazo |
| ARCO-2026-0002 | Portabilidad | Bolsa de trabajo | 2026-01-24 | 2026-02-02 | 6 | Atendida en plazo |
| ARCO-2026-0003 | Acceso | Gestión de personal | 2026-01-16 | 2026-01-30 | 10 | Atendida en plazo |
| ARCO-2026-0004 | Acceso | Bienestar universitario | 2026-01-05 | 2026-01-16 | 9 | Atendida en plazo |
| ARCO-2026-0005 | Acceso | Matrícula y registro académico | 2026-02-21 | 2026-03-11 | 13 | Atendida fuera de plazo |
| ARCO-2026-0006 | Acceso | Admisión | 2026-02-10 | 2026-02-19 | 7 | Atendida en plazo |
| ARCO-2026-0007 | Rectificación | Bolsa de trabajo | 2026-02-15 | 2026-02-23 | 6 | Atendida en plazo |
| ARCO-2026-0008 | Rectificación | Gestión de personal | 2026-03-03 | 2026-03-16 | 9 | Atendida en plazo |
| ARCO-2026-0009 | Cancelación | Bienestar universitario | 2026-03-21 | 2026-03-26 | 4 | Atendida en plazo |
| ARCO-2026-0010 | Oposición | Matrícula y registro académico | 2026-03-09 | 2026-03-19 | 8 | Atendida en plazo |
| ARCO-2026-0011 | Acceso | Admisión | 2026-04-24 | 2026-05-08 | 9 | Atendida en plazo |
| ARCO-2026-0012 | Portabilidad | Bolsa de trabajo | 2026-04-13 | 2026-04-17 | 4 | Atendida en plazo |
| ARCO-2026-0013 | Rectificación | Gestión de personal | 2026-04-05 | 2026-04-17 | 10 | Atendida en plazo |
| ARCO-2026-0014 | Acceso | Bienestar universitario | 2026-04-04 | 2026-04-09 | 4 | Atendida en plazo |
| ARCO-2026-0015 | Acceso | Matrícula y registro académico | 2026-05-24 | 2026-06-02 | 7 | Atendida en plazo |
| ARCO-2026-0016 | Acceso | Admisión | 2026-05-12 | 2026-05-25 | 9 | Atendida en plazo |
| ARCO-2026-0017 | Rectificación | Bolsa de trabajo | 2026-05-05 | 2026-05-11 | 4 | Atendida en plazo |
| ARCO-2026-0018 | Rectificación | Gestión de personal | 2026-06-11 | 2026-06-25 | 10 | Atendida en plazo |
| ARCO-2026-0019 | Cancelación | Bienestar universitario | 2026-06-19 | 2026-07-03 | 9 | Atendida en plazo |
| ARCO-2026-0020 | Oposición | Matrícula y registro académico | 2026-06-14 | 2026-06-18 | 4 | Atendida en plazo |
| ARCO-2026-0021 | Acceso | Admisión | 2026-07-24 | 2026-08-12 | 10 | Atendida en plazo |
| ARCO-2026-0022 | Portabilidad | Bolsa de trabajo | 2026-07-16 | 2026-07-31 | 8 | Atendida en plazo |
| ARCO-2026-0023 | Rectificación | Gestión de personal | 2026-07-10 | 2026-07-27 | 10 | Atendida en plazo |
| ARCO-2026-0024 | Acceso | Bienestar universitario | 2026-07-17 | 2026-08-03 | 8 | Atendida en plazo |
| ARCO-2026-0025 | Acceso | Matrícula y registro académico | 2026-08-05 | 2026-08-17 | 7 | Atendida en plazo |
| ARCO-2026-0026 | Acceso | Admisión | 2026-08-04 | 2026-08-18 | 9 | Atendida en plazo |
| ARCO-2026-0027 | Rectificación | Bolsa de trabajo | 2026-08-18 | 2026-09-01 | 10 | Atendida en plazo |
| ARCO-2026-0028 | Rectificación | Gestión de personal | 2026-09-05 | 2026-09-16 | 8 | Atendida en plazo |
| ARCO-2026-0029 | Cancelación | Bienestar universitario | 2026-09-07 | 2026-09-17 | 8 | Atendida en plazo |
| ARCO-2026-0030 | Oposición | Matrícula y registro académico | 2026-09-18 | 2026-09-28 | 6 | Atendida en plazo |
| ARCO-2026-0031 | Acceso | Admisión | 2026-10-05 | — | 7 | En proceso (quedan 3 días hábiles) |
| ARCO-2026-0032 | Portabilidad | Bolsa de trabajo | 2026-10-06 | — | 6 | En proceso (quedan 4 días hábiles) |

## Respuestas a solicitudes de acceso (texto registrado)

| Caso | Respuesta | Nota de respuesta |
|---|---|---|
| ARCO-2026-0001 | 2026-01-22 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0003 | 2026-01-30 | El titular pidió copia de sus datos; se le informó qué datos se tratan (no se entregó copia) |
| ARCO-2026-0004 | 2026-01-16 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0005 | 2026-03-11 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0006 | 2026-02-19 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0011 | 2026-05-08 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0014 | 2026-04-09 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0015 | 2026-06-02 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0016 | 2026-05-25 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0021 | 2026-08-12 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0024 | 2026-08-03 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0025 | 2026-08-17 | Se informó al titular qué datos se tratan y con qué finalidad |
| ARCO-2026-0026 | 2026-08-18 | Se informó al titular qué datos se tratan y con qué finalidad |

---

# RG-09 Prueba sobre registros: estado de aprobación de los documentos de evidencia

| Campo | Valor |
|---|---|
| Código | RG-09 |
| Fuente | BD-PIMS-UNSA · core_document + encabezados |
| Registro equivalente | lista maestra de documentos |
| Corte | 2026-10-15 |
| Requisitos | 7.5.2, 7.5.3 |

**Consulta (regla fija, sin IA):** cada documento de evidencia debe estar aprobado y vigente, según su encabezado y la lista maestra de la BD; un documento en borrador, pendiente de aprobación o en revisión es excepción.

**Población:** 28 documentos de evidencia (100 % revisado).

**Resultado:** 2 excepción(es): SIM-PIMS-05, SIM-PIMS-08

## Documentos de evidencia frente a la lista maestra

| Documento | Versión (encabezado) | Estado (encabezado) | Aprobado por (encabezado) | Estado en la lista maestra | Versión en la lista maestra | Última aprobación registrada | Excepción |
|---|---|---|---|---|---|---|---|
| SIM-PIMS-01 | 3.1 | — | Consejo Universitario — Acuerdo simulada N.° 0130-2026-CU | Vigente | 3.1 | 2026-02-16 | — |
| SIM-PIMS-02 | 3.1 | — | Consejo Universitario — Acuerdo simulada N.° 0130-2026-CU | Vigente | 3.1 | 2026-02-16 | — |
| SIM-PIMS-03 | 3.1 | — | Rectorado — Resolución Rectoral simulada N.° 0131-2026-R | Vigente | 3.1 | 2026-03-10 | — |
| SIM-PIMS-04 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0123-2026-CPSI | Vigente | 3.1 | 2026-03-02 | — |
| SIM-PIMS-05 | 3.1 | Presentado al CPSI; **pendiente de aprobación** | — | En revisión | 3.1 | 2025-06-16 | en borrador o pendiente; lista maestra: En revisión |
| SIM-PIMS-06 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0116-2026-CPSI | Vigente | 3.1 | 2026-02-02 | — |
| SIM-PIMS-07 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0123-2026-CPSI | Vigente | 3.1 | 2026-03-02 | — |
| SIM-PIMS-08 | 3.1 (borrador) | Borrador — **en uso desde marzo de 2026** | — (pendiente de firma) | En revisión | 3.1 | 2025-06-16 | sin aprobación; en borrador o pendiente; lista maestra: En revisión |
| SIM-PIMS-09 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-10 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0137-2026-CPSI | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-11 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0141-2026-CPSI | Vigente | 3.1 | 2026-03-20 | — |
| SIM-PIMS-12 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0123-2026-CPSI | Vigente | 3.1 | 2026-03-02 | — |
| SIM-PIMS-13 | 3.1 | — | Rector(a) (firma simulada) | Vigente | 3.1 | 2026-07-28 | — |
| SIM-PIMS-14 | 3.1 — corte al 2026-10-15 | — | — | Vigente | 3.1 | 2026-10-15 | — |
| SIM-PIMS-15 | 3.1 | — | Rectorado — Resolución Rectoral simulada N.° 0131-2026-R | Vigente | 3.1 | 2026-03-10 | — |
| SIM-PIMS-16 | 3.1 | — | Rectorado — Resolución Rectoral simulada N.° 0131-2026-R | Vigente | 3.1 | 2026-03-10 | — |
| SIM-PIMS-17 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0137-2026-CPSI | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-18 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-02-02 | — |
| SIM-PIMS-19 | 3.1 — AUD-2026-001 | — | — | Vigente | 3.1 | 2026-11-09 | — |
| SIM-PIMS-20 | 3.0 | — | Jefa de la OPDP | Vigente | 3.0 | 2025-12-15 | — |
| SIM-PIMS-23 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-24 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-26 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-03-16 | — |
| SIM-PIMS-29 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-06-30 | — |
| SIM-PIMS-30 | 3.1 | — | Comité de Privacidad y Seguridad de la Información (CPSI) — Acta simulada N.° 0130-2026-CPSI | Vigente | 3.1 | 2026-02-16 | — |
| SIM-PIMS-31 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-10-15 | — |
| SIM-PIMS-32 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-10-15 | — |
| SIM-PIMS-33 | 3.1 | — | Jefa de la OPDP | Vigente | 3.1 | 2026-02-16 | — |
