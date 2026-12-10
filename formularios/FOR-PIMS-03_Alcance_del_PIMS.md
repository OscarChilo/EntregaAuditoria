# Documento sobre el alcance del PIMS

> **Formulario adaptado** de `03_Documento_sobre_el_alcance_del_SGSI/Documento_sobre_el_alcance_del_SGSI_ES.docx` (ISO 27001:2013, 4.3).
> Base: **ISO/IEC 27701:2025, 4.1, 4.2 y 4.3**.
> **Cambios respecto del original:**
> - El alcance debe **incluir el tratamiento de IIP** (4.3) e indicar el **rol** de la UNSA en cada tratamiento (4.1).
> - Se agregan las categorías de titulares y de datos, y las interfaces con el SGSI y con el sistema de gestión de IA.
> - Las unidades orgánicas se toman del **organigrama de la UNSA** (paso C).
>
> Versión poblada de demostración: SIM-PIMS-01 (2026).

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-03 |
| Versión / fecha | {{versión}} / {{AAAA-MM-DD}} |
| Elaborado por | {{rol: Jefe de la OPDP}} |
| Aprobado por | {{Rectorado — resolución N.°}} |

## Historial de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | {{2019}} | Alcance del PIMS como extensión del alcance del SGSI (ISO/IEC 27701:2019, 5.2.3) |
| 2.0 | {{2022}} | {{p. ej., nuevos procesos o sistemas en la nube}} |
| 3.0 | {{2025}} | PIMS independiente (ISO/IEC 27701:2025, 4.3); rol responsable / encargado por tratamiento |

## 1. Objetivo, alcance y usuarios

Definir los límites y la aplicabilidad del PIMS de la UNSA. Usuarios: la alta dirección, el CPSI, la OPDP, los dueños de proceso, los auditores y los demás agentes del PIMS, que lo usan como referencia común.

## 2. Documentos de referencia

- ISO/IEC 27701:2025, 4.1–4.3.
- Estatuto de la UNSA (fines y funciones de la universidad) y organigrama vigente.
- Lista de requisitos legales y de partes interesadas (FOR-PIMS-02).
- Registro de actividades de tratamiento (SIM-PIMS-09).

## 3. Rol de la UNSA en el tratamiento de IIP (4.1)

| Tratamiento | Rol | Tabla del Anexo A aplicable |
|---|---|---|
| {{Datos de postulantes, estudiantes, egresados, docentes, personal y visitantes}} | Responsable | A.1 + A.3 |
| {{Exámenes del Centro de Idiomas por encargo de instituciones en convenio}} | Encargado | A.2 + A.3 |
| {{Convenios con otra entidad que decide en conjunto}} | Corresponsable | A.1 (A.1.2.8) + A.3 |

## 4. Definición del alcance (4.3)

### 4.1 Procesos y tratamientos de IIP incluidos

| Proceso (mapa de procesos) | Unidad orgánica responsable (organigrama) | Titulares | Categorías de datos | ¿Datos sensibles? |
|---|---|---|---|---|
| {{Admisión}} | {{}} | {{Postulantes (incluye menores de edad)}} | {{Identificación, contacto, académicos}} | {{No / Sí: …}} |
| {{Matrícula y registro académico}} | {{}} | {{Estudiantes}} | {{}} | {{}} |
| {{Bienestar universitario}} | {{}} | {{Estudiantes}} | {{Salud, socioeconómicos}} | {{Sí}} |
| {{Gestión de personal}} | {{}} | {{Docentes y administrativos}} | {{Laborales, salud}} | {{Sí}} |
| {{Biblioteca y repositorio}} | {{}} | {{}} | {{}} | {{}} |
| {{Bolsa de trabajo y egresados}} | {{}} | {{}} | {{}} | {{}} |
| {{Centro de Idiomas (encargado)}} | {{}} | {{Examinados de instituciones en convenio}} | {{}} | {{}} |

### 4.2 Unidades orgánicas

{{Lista de unidades del organigrama incluidas y cómo se separan de las no incluidas.}}

### 4.3 Ubicaciones

{{Campus y sedes incluidos; centro de datos; ubicaciones virtuales.}}

### 4.4 Sistemas, redes e infraestructura que tratan IIP

| Sistema | Proceso | Administrador | Ubicación (local / nube, país) | Encargado externo |
|---|---|---|---|---|
| {{Sistema académico}} | {{}} | {{OUIS}} | {{}} | {{}} |

### 4.5 Exclusiones y justificación

| Exclusión | Justificación | Quién la gestiona |
|---|---|---|
| {{Investigación clínica con seres humanos}} | {{Regulación específica; comité de ética}} | {{}} |

### 4.6 Interfaces y dependencias

| Interfaz | Con qué sistema de gestión o agente | Qué se intercambia |
|---|---|---|
| Seguridad de la información | SGSI (ISO/IEC 27001:2022), si existe | Controles de A.3; riesgos de seguridad |
| Uso de sistemas de IA | ISO/IEC 42001:2023 (Agente de Auditoría y otros agentes del PIMS) | Evaluación de impacto; uso previsto |
| Calidad universitaria | Sistema de gestión de calidad | Información para licenciamiento y acreditación |

## 5. Cuestiones y requisitos considerados (4.3)

Se consideraron las cuestiones externas e internas de {{documento de contexto, §…}} y los requisitos de las partes interesadas de FOR-PIMS-02.

## 6. Validez y gestión del documento

Este documento es válido desde {{fecha}}. Su propietario es el {{rol: Jefe de la OPDP}}. Se revisa al menos una vez al año y cuando cambian los procesos, las unidades orgánicas o los sistemas.

Criterios de eficacia:

- tratamientos detectados por la auditoría que no figuran en el alcance;
- incidentes causados por una definición poco clara del alcance.

{{cargo}} · {{nombre}} · {{firma}}
