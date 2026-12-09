# Inventario de activos de datos personales

> **DOCUMENTO SINTÉTICO — SIMULACIÓN ACADÉMICA.** Elaborado para el TIF de Auditoría de Sistemas (UNSA, 2026-B). No es un documento oficial de la Universidad Nacional de San Agustín de Arequipa. Unidades, personas, cargos, correos y cifras son ficticios.

| Campo | Valor |
|---|---|
| Código | SIM-PIMS-28 |
| Versión | 1.0 |
| Fecha de aprobación | 2019-09-02 |
| Elaborado por | Oficina Universitaria de Informática y Sistemas (OUIS) |
| Aprobado por | Jefe de la OUIS (coordinador del PIMS) |
| Clasificación | Uso interno |

## 1. Propósito

Identificar los activos que contienen datos personales, su dueño y su valoración (control A.8.1.1 de ISO/IEC 27001:2013, aplicado con ISO/IEC 27701:2019). Cada activo de datos personales corresponde a una actividad del registro de tratamientos (SIM-PIMS-09) y tiene su evaluación de impacto (SIM-PIMS-22).

## 2. Inventario

| Código | Activo | RAT | Proceso | Dueño | Custodio | Clasificación | C-I-D | Valor | Rol UNSA | Ubicación |
|---|---|---|---|---|---|---|---|---|---|---|
| ACT-INF-001 | Base de datos de postulantes | RAT-01 | PR-O01 | Directora de Admisión | Jefe de la OUIS | Confidencial | 4-4-3 | 3.67 | Responsable | Centro de datos de la OUIS |
| ACT-INF-002 | Sistema académico (matrícula y registro) | RAT-02 | PR-O02 | Director de Servicios Académicos | Jefe de la OUIS | Confidencial | 4-5-4 | 4.33 | Responsable | Centro de datos de la OUIS |
| ACT-INF-003 | Historias clínicas y fichas socioeconómicas | RAT-03 | PR-O03 | Jefa de la Unidad de Salud y Psicopedagogía | Jefa de la Unidad de Salud y Psicopedagogía | Restringida | 5-4-3 | 4.0 | Responsable | Archivo con llave del tópico y sistema de bienestar |
| ACT-INF-004 | Legajos y planillas del personal | RAT-04 | PR-S01 | Jefe de la Unidad de Recursos Humanos | Jefe de la Unidad de Recursos Humanos | Confidencial | 4-5-4 | 4.33 | Responsable | Archivo de personal y sistema de planillas |
| ACT-INF-005 | Base de egresados y bolsa de trabajo | RAT-06 | PR-O04 | Jefa de la Unidad de Desarrollo Estudiantil, del Egresado y Graduado | Jefe de la OUIS | Confidencial | 3-3-2 | 2.67 | Responsable | Portal de la bolsa de trabajo |
| ACT-INF-006 | Notas de exámenes por convenio (Centro de Idiomas) | RAT-07 | PR-O07 | Director del Centro de Idiomas | Director del Centro de Idiomas | Confidencial | 3-4-2 | 3.0 | Encargado | Sistema del Centro de Idiomas |

Valoración: confidencialidad, integridad y disponibilidad de 1 a 5; valor = promedio simple.

## 3. Reglas

- El dueño del proceso registra el activo antes de empezar a tratar los datos; la OUIS verifica que figure en el registro de tratamientos.
- El inventario se revisa una vez al año y cada vez que se incorpora un servicio o proveedor nuevo.
