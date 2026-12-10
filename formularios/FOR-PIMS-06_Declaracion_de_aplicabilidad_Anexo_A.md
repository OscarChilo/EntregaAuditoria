# Declaración de aplicabilidad del PIMS

> **Formulario adaptado** de `06_Declaracion_de_aplicabilidad/Declaracion_de_aplicabilidad_ES.docx`, que listaba los 114 controles del Anexo A de ISO 27001:2013.
> Base: **ISO/IEC 27701:2025, 6.1.3 e)**. Lista los **78 controles del Anexo A** de 27701:2025:
>
> - Tabla A.1: 31 controles para responsables del tratamiento.
> - Tabla A.2: 18 controles para encargados del tratamiento.
> - Tabla A.3: 29 controles de seguridad para ambos roles.
>
> **Cambios respecto del original:**
>
> 1. Se agrega la columna **Rol** (responsable / encargado / ambos).
> 2. Se agregan las columnas de equivalencia con **27701:2019** y **27001:2022**, para la línea de tiempo 2019–2026.
> 3. Se separan «Implementado» (6.1.3 e) y «Documento o evidencia», que es lo que verifica el agente.
> 4. Se agrega el riesgo que justifica cada control (6.1.3 a–b).
> 5. La aceptación de riesgos residuales se ajusta a 6.1.3 g).

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-06 |
| Versión / fecha | {{versión}} / {{AAAA-MM-DD}} |
| Elaborado por | {{rol: Jefe de la OPDP}} |
| Aprobado por | {{CPSI — acta N.°}} (SIM-PIMS-03: el CPSI aprueba la declaración de aplicabilidad) |
| Edición de la norma | {{ISO/IEC 27701:2025}} |

## Historial de versiones

| Versión | Fecha | Norma de referencia | Cambio |
|---|---|---|---|
| 1.0 | {{2019}} | ISO/IEC 27701:2019 (cláusulas 7 y 8; Anexos A y B) sobre la declaración de aplicabilidad del SGSI (ISO/IEC 27001:2013, 114 controles) | Versión inicial |
| 2.0 | {{2022}} | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 (93 controles) | Actualización de los controles de seguridad |
| 3.0 | {{2025}} | ISO/IEC 27701:2025 (78 controles; PIMS independiente) | Nueva estructura: Tablas A.1, A.2 y A.3 |

## 1. Objetivo, alcance y usuarios

Definir qué controles del Anexo A de ISO/IEC 27701:2025 aplica la UNSA, con qué justificación, si están implementados y con qué evidencia. Excluir un control requiere una justificación (6.1.3 e): por ejemplo, que la evaluación de riesgos no lo considere necesario, o que no lo exija la ley aplicable.

La declaración se aplica a todo el alcance del PIMS (FOR-PIMS-03).

Usuarios: el CPSI, la OPDP, los dueños de proceso, los auditores internos y el Agente de Auditoría, que la usa como criterio para la Parte 2 de la lista de verificación (FOR-PIMS-10-A3).

## 2. Documentos de referencia

- ISO/IEC 27701:2025, 6.1.3 y Anexos A, B y F.
- Metodología de evaluación de riesgos de privacidad (SIM-PIMS-04) e informe de tratamiento (SIM-PIMS-05). Los mantiene el Agente de Riesgos.
- Registro de actividades de tratamiento (SIM-PIMS-09).
- Lista de requisitos legales (FOR-PIMS-02).

## 3. Criterios para completar la tabla

| Columna | Cómo se completa |
|---|---|
| ID 2019 | Identificador equivalente en ISO/IEC 27701:2019. **Tabla A.3:** tomado del Anexo F, Tabla F.1. **Tablas A.1 y A.2 (marcados con \*):** deducido de la numeración y de los títulos, ya que 2019 usaba A.7.x.y y B.8.x.y con los mismos grupos y uno menos en el último número. El Anexo F de la traducción no cubre estas tablas: **verificar en el PDF**. |
| Equiv. 27001:2022 | Control del Anexo A de ISO/IEC 27001:2022 con el mismo nombre (solo Tabla A.3). **Contrastado con la BD-PIMS-UNSA (semillas de GESTITEL)** (`core_annexacontrol.equivalent_controls`, 2026-12-02): los 29 controles coinciden. |
| Rol | Rol de la UNSA en el tratamiento. Los controles de A.2 aplican solo si la UNSA es encargada; por ejemplo, el Centro de Idiomas para instituciones en convenio (SIM-PIMS-01 §4). |
| Aplicable | Sí / No. |
| Justificación | Riesgo, requisito legal o contractual que lo exige; o motivo de la exclusión. |
| Implementado | Sí / Parcial / No (6.1.3 e). |
| Documento o evidencia | Código del documento y sección (p. ej., SIM-PIMS-09 §3). |
| Riesgo asociado | Código del riesgo en el registro de riesgos (Agente de Riesgos). |

**Nota sobre A.3.11:**

- En la Tabla A.3, A.3.11 se titula «Planificación y preparación de la gestión de incidentes». Ese título coincide con 27001:2022 5.24.
- En la Tabla F.1, en cambio, A.3.11 se relaciona con el control 6.13.1.4 de 2019, «Evaluación y decisión sobre eventos», que equivale a 27001:2022 5.25.
- **Resuelto (2026-12-02):** la BD-PIMS-UNSA (semillas heredadas del esquema de referencia GESTITEL) vincula A.3.11 con **27001:2022 5.24** (`core_annexacontrol`). Se mantiene 5.24 y se toma la Tabla F.1 solo como la referencia histórica a 2019.

## 4. Aplicabilidad de los controles

### Tabla A.1 — Controles para **responsables** del tratamiento de IIP


#### A.1.2 Condiciones para la recogida y el tratamiento

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.1.2.2 | A.7.2.1* | — | Identificar y documentar la finalidad | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.3 | A.7.2.2* | — | Identificar la base lícita | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.4 | A.7.2.3* | — | Determinar cuándo y cómo se ha de obtener el consentimiento | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.5 | A.7.2.4* | — | Obtener y registrar el consentimiento | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.6 | A.7.2.5* | — | Evaluación de impacto en la privacidad | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.7 | A.7.2.6* | — | Contratos con encargados del tratamiento de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.8 | A.7.2.7* | — | Corresponsable del tratamiento de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.2.9 | A.7.2.8* | — | Registros relacionados con el tratamiento de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.1.3 Obligaciones con los titulares de IIP

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.1.3.2 | A.7.3.1* | — | Determinar y cumplir las obligaciones con los titulares de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.3 | A.7.3.2* | — | Determinar la información para los titulares de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.4 | A.7.3.3* | — | Proporcionar información a los titulares de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.5 | A.7.3.4* | — | Proporcionar un mecanismo para modificar o retirar el consentimiento | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.6 | A.7.3.5* | — | Proporcionar un mecanismo para oponerse al tratamiento de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.7 | A.7.3.6* | — | Acceso, rectificación o supresión | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.8 | A.7.3.7* | — | Obligaciones de los responsables del tratamiento de IIP de informar a terceros | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.9 | A.7.3.8* | — | Proporcionar copia de la IIP tratada | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.10 | A.7.3.9* | — | Gestión de solicitudes | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.3.11 | A.7.3.10* | — | Toma de decisiones automatizada | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.1.4 Privacidad desde el diseño y por defecto

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.1.4.2 | A.7.4.1* | — | Limitar la recogida | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.3 | A.7.4.2* | — | Limitar el tratamiento | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.4 | A.7.4.3* | — | Exactitud y calidad | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.5 | A.7.4.4* | — | Objetivos de minimización de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.6 | A.7.4.5* | — | Desidentificación y supresión de IIP al final del tratamiento | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.7 | A.7.4.6* | — | Archivos temporales | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.8 | A.7.4.7* | — | Conservación | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.9 | A.7.4.8* | — | Eliminación | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.4.10 | A.7.4.9* | — | Controles de transmisión de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.1.5 Compartición, transferencia y divulgación de IIP

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.1.5.2 | A.7.5.1* | — | Identificar la base para la transferencia de IIP entre jurisdicciones | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.5.3 | A.7.5.2* | — | Países y organizaciones internacionales a los que se puede transferir la IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.5.4 | A.7.5.3* | — | Registros de transferencia de IIP | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.1.5.5 | A.7.5.4* | — | Registros de divulgaciones de IIP a terceros | Responsable | {{}} | {{}} | {{}} | {{}} | {{}} |

### Tabla A.2 — Controles para **encargados** del tratamiento de IIP


#### A.2.2 Condiciones para la recogida y el tratamiento

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.2.2.2 | B.8.2.1* | — | Acuerdo con el cliente | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.2.3 | B.8.2.2* | — | Fines de la organización | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.2.4 | B.8.2.3* | — | Uso para mercadotecnia y publicidad | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.2.5 | B.8.2.4* | — | Instrucción infractora | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.2.6 | B.8.2.5* | — | Obligaciones del cliente | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.2.7 | B.8.2.6* | — | Registros relacionados con el tratamiento de IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.2.3 Obligaciones con los titulares de IIP

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.2.3.2 | B.8.3.1* | — | Cumplir las obligaciones con los titulares de IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.2.4 Privacidad desde el diseño y por defecto

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.2.4.2 | B.8.4.1* | — | Archivos temporales | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.4.3 | B.8.4.2* | — | Devolución, transferencia o eliminación de IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.4.4 | B.8.4.3* | — | Controles de transmisión de IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |

#### A.2.5 Compartición, transferencia y divulgación de IIP

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.2.5.2 | B.8.5.1* | — | Base para la transferencia de IIP entre jurisdicciones | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.3 | B.8.5.2* | — | Países y organizaciones internacionales a los que se puede transferir la IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.4 | B.8.5.3* | — | Registros de divulgaciones de IIP a terceros | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.5 | B.8.5.4* | — | Notificación de solicitudes de divulgación de IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.6 | B.8.5.5* | — | Divulgaciones de IIP jurídicamente vinculantes | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.7 | B.8.5.6* | — | Divulgación de los subcontratistas utilizados para tratar IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.8 | B.8.5.7* | — | Contratación de un subcontratista para tratar IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2.5.9 | B.8.5.8* | — | Cambio de subcontratista para tratar IIP | Encargado | {{}} | {{}} | {{}} | {{}} | {{}} |

### Tabla A.3 — Controles de seguridad para responsables **y** encargados

| ID 2025 | ID 2019 | Equiv. 27001:2022 | Control | Rol | Aplicable (Sí/No) | Justificación de inclusión o exclusión | Implementado (Sí/Parcial/No) | Documento o evidencia | Riesgo asociado |
|---|---|---|---|---|---|---|---|---|---|
| A.3.3 | 6.2.1.1, 6.2.1.2 | 5.1 | Políticas de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.4 | 6.3.1.1 | 5.2 | Roles y responsabilidades de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.5 | 6.5.2.1 | 5.12 | Clasificación de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.6 | 6.5.2.2 | 5.13 | Etiquetado de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.7 | 6.10.2.1, 6.10.2.2, 6.10.2.3 | 5.14 | Transferencia de información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.8 | 6.6.2.1 | 5.16 | Gestión de identidades | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.9 | 6.6.2.2, 6.6.2.5, 6.6.2.6 | 5.18 | Derechos de acceso | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.10 | 6.12.1.1, 6.12.1.2 | 5.20 | Tratamiento de la seguridad de la información en los acuerdos con proveedores | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.11 | 6.13.1.4 | 5.24 | Planificación y preparación de la gestión de incidentes de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.12 | 6.13.1.5 | 5.26 | Respuesta a incidentes de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.13 | 6.15.1.1, 6.15.1.5 | 5.31 | Requisitos legales, estatutarios, reglamentarios y contractuales | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.14 | 6.15.1.3 | 5.33 | Protección de los registros | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.15 | 6.15.2.1 | 5.35 | Revisión independiente de la seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.16 | 6.15.2.2, 6.15.2.3 | 5.36 | Cumplimiento de las políticas, reglas y normas de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.17 | 6.4.2.2 | 6.3 | Concienciación, educación y formación en seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.18 | 6.10.2.4 | 6.6 | Acuerdos de confidencialidad o de no divulgación | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.19 | 6.8.2.9 | 7.7 | Escritorio limpio y pantalla limpia | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.20 | 6.5.3.1, 6.5.3.2, 6.5.3.3, 6.8.2.5 | 7.10 | Medios de almacenamiento | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.21 | 6.8.2.7 | 7.14 | Eliminación o reutilización segura de equipos | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.22 | 6.3.2.1, 6.8.2.8 | 8.1 | Dispositivos finales de usuario | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.23 | 6.6.4.2 | 8.5 | Autenticación segura | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.24 | 6.9.3.1 | 8.13 | Copia de seguridad de la información | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.25 | 6.9.4.1, 6.9.4.2, 6.9.4.3 | 8.15 | Registro de eventos (*logging*) | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.26 | 6.7.1.1, 6.7.1.2 | 8.24 | Uso de la criptografía | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.27 | 6.11.2.1 | 8.25 | Ciclo de vida de desarrollo seguro | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.28 | 6.11.1.2, 6.11.1.3 | 8.26 | Requisitos de seguridad de las aplicaciones | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.29 | 6.11.2.5 | 8.27 | Principios de arquitectura e ingeniería de sistemas seguros | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.30 | 6.11.2.7 | 8.30 | Desarrollo externalizado | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3.31 | 6.11.3.1 | 8.33 | Información de prueba | Ambos | {{}} | {{}} | {{}} | {{}} | {{}} |

### Controles adicionales (no incluidos en el Anexo A)

6.1.3, NOTA 4: el Anexo A no es exhaustivo y se pueden agregar controles.

| ID interno | Control | Justificación | Implementado | Documento o evidencia |
|---|---|---|---|---|
| {{CTL-UNSA-01}} | {{p. ej., tratamiento de datos de menores de edad (postulantes)}} | {{Ley N.° 29733 y su reglamento}} | {{}} | {{}} |

## 5. Resumen

| Tabla | Total | Aplicables | Excluidos | Implementados | Parciales | No implementados |
|---|---|---|---|---|---|---|
| A.1 | 31 | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.2 | 18 | {{}} | {{}} | {{}} | {{}} | {{}} |
| A.3 | 29 | {{}} | {{}} | {{}} | {{}} | {{}} |
| **Total** | **78** | {{}} | {{}} | {{}} | {{}} | {{}} |

## 6. Aceptación de los riesgos de privacidad residuales (6.1.3 g)

Los propietarios de los riesgos (los dueños de proceso, según SIM-PIMS-03) aceptan:

- los riesgos con un nivel igual o menor que {{criterio de aceptación de SIM-PIMS-04}};
- los riesgos que siguen sobre ese nivel después de aplicar los controles, que se detallan a continuación.

| N.° | Tratamiento de IIP | Propietario del riesgo | Riesgo (para el titular / para la UNSA) | Controles aplicados | Riesgo residual | Aceptado por / fecha |
|---|---|---|---|---|---|---|
| {{}} | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} |

## 7. Validez y gestión del documento

Este documento es válido desde {{fecha}}. Su propietario es el {{rol: Jefe de la OPDP}}. Se revisa:

- al menos una vez al año;
- cuando cambian los riesgos o la normativa;
- cuando cambia la edición de la norma.

Criterios de eficacia:

- número de controles declarados como implementados sin evidencia (detectados por la auditoría);
- número de controles excluidos sin justificación;
- antigüedad de la última revisión.

{{cargo}} · {{nombre}} · {{firma}}
