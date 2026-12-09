# Inventario de activos de datos personales

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, correos y cifras son ficticios.

| Campo | Valor |
|---|---|
| Código | SIM-PIMS-28 |
| Versión | 3.1 |
| Fecha de aprobación | 2026-05-04 |
| Elaborado por | Oficina de Protección de Datos Personales (OPDP) |
| Aprobado por | Jefa de la OPDP |
| Clasificación | Uso interno |

## 1. Propósito

Identificar los activos que contienen datos personales, su dueño y su valoración (control 5.9 de ISO/IEC 27001:2022, aplicado con ISO/IEC 27701:2025). Cada activo de datos personales corresponde a una actividad del registro de tratamientos (SIM-PIMS-09) y tiene su evaluación de impacto (SIM-PIMS-22).

## 2. Inventario

| Código | Activo | RAT | Proceso | Dueño | Custodio | Clasificación | C-I-D | Valor | Rol UNSA | Ubicación |
|---|---|---|---|---|---|---|---|---|---|---|
| ACT-INF-001 | Base de datos de postulantes | RAT-01 | PR-O01 | Directora de Admisión | Jefe de la OTI | Confidencial | 4-4-3 | 3.67 | Responsable | Centro de datos de la OTI |
| ACT-INF-002 | Sistema académico (matrícula y registro) | RAT-02 | PR-O02 | Director de Servicios Académicos | Jefe de la OTI | Confidencial | 4-5-4 | 4.33 | Responsable | Centro de datos de la OTI |
| ACT-INF-003 | Historias clínicas y fichas socioeconómicas | RAT-03 | PR-O03 | Jefa de la Unidad de Salud y Psicopedagogía | Jefa de la Unidad de Salud y Psicopedagogía | Restringida | 5-4-3 | 4.0 | Responsable | Archivo con llave del tópico y sistema de bienestar |
| ACT-INF-004 | Legajos y planillas del personal | RAT-04 | PR-S01 | Jefe de la Unidad de Recursos Humanos | Jefe de la Unidad de Recursos Humanos | Confidencial | 4-5-4 | 4.33 | Responsable | Archivo de personal y sistema de planillas |
| ACT-SRV-001 | Plataforma de aulas virtuales en la nube | RAT-05 | PR-O02 | Director de Servicios Académicos | Jefe de la OTI | Interna | 3-3-5 | 3.67 | Responsable | Nube del proveedor (servidores en el extranjero) |
| ACT-INF-005 | Base de egresados y bolsa de trabajo | RAT-06 | PR-O04 | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | Jefe de la OTI | Confidencial | 3-3-2 | 2.67 | Responsable | Portal de la bolsa de trabajo |
| ACT-INF-006 | Notas de exámenes por convenio (Centro de Idiomas) | RAT-07 | PR-O07 | Director del Centro de Idiomas | Director del Centro de Idiomas | Confidencial | 3-4-2 | 3.0 | Encargado | Sistema del Centro de Idiomas |
| ACT-INF-007 | Registro de proyectos y participantes de investigación | RAT-08 | PR-O05 | Director de Investigación | Director de Investigación | Confidencial | 4-3-2 | 3.0 | Responsable | Sistema de gestión de la investigación |
| ACT-SRV-002 | Correo institucional en la nube | — | PR-S02 | Jefe de la OTI | Jefa de la Unidad de Sistemas de Información, Redes y Telecomunicaciones | Interna | 4-3-5 | 4.0 | Responsable | Nube del proveedor de correo |
| ACT-SRV-003 | Telepsicología (videoconsultas y fichas en línea) | — | PR-O03 | Jefa de la Unidad de Salud y Psicopedagogía | Jefe de la OTI | Restringida | 5-4-4 | 4.33 | Responsable | Plataforma de videoconsulta en la nube |

Valoración: confidencialidad, integridad y disponibilidad de 1 a 5; valor = promedio simple.

## 3. Reglas

- El dueño del proceso registra el activo antes de empezar a tratar los datos; la OPDP verifica que figure en el registro de tratamientos.
- El inventario se revisa una vez al año y cada vez que se incorpora un servicio o proveedor nuevo.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2019-09-02 | Inventario inicial (hoja de cálculo de la OUIS). |
| 2.0 | 2022-08-15 | Inventario en el Sistema PIMS-UNSA; actividad de investigación. |
| 2.2 | 2024-08-01 | Alta del correo en la nube. |
| 3.0 | 2025-06-16 | Revisión trienal. |
| 3.1 | 2026-05-04 | Alta del activo de telepsicología. Adecuación a ISO/IEC 27701:2025. |
