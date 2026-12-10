# Procedimiento de control de la información documentada del PIMS

> **Formulario adaptado** de `00_Procedimiento_para_control_de_documentos_y_registros/…_ES.docx` (ISO 27001:2013 7.5; ISO 22301; BS 25999-2).
> Base: **ISO/IEC 27701:2025, 7.5.1–7.5.3** y control **A.3.14** (protección de los registros).
> **Cambios respecto del original:**
>
> 1. Se eliminan ISO 22301 y BS 25999-2.
> 2. Se agrega una **regla de versiones** que da trazabilidad a las versiones 2019, 2022 y 2025.
> 3. Se agrega la **lista maestra de documentos** que usan los agentes.
> 4. La conservación de registros con IIP se limita a lo necesario (A.1.4.8).
> 5. El registro de documentos externos incluye las normas ISO y la ley.
>
> Versión poblada de demostración: SIM-PIMS-08. En el proyecto, este procedimiento lo opera el **Agente de Gestión de Documentos**; el Agente de Auditoría lo verifica.

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-00 |
| Versión / fecha | {{versión}} / {{AAAA-MM-DD}} |
| Propietario | {{rol: Jefe de la OPDP}} |

## 1. Objetivo, alcance y usuarios

Asegurar que la información documentada del PIMS se crea, revisa, aprueba, distribuye, protege, conserva y retira de forma controlada, sin importar el soporte en que esté. Usuarios: todo el personal incluido en el alcance del PIMS (FOR-PIMS-03).

## 2. Documentos de referencia

- ISO/IEC 27701:2025, 7.5 y A.3.14.
- Política de privacidad de la información.
- Política de clasificación de la información (A.3.5 y A.3.6).

## 3. Identificación y formato (7.5.2)

| Elemento | Regla |
|---|---|
| Código | `FOR-PIMS-NN` (formularios y procedimientos), `POL-PIMS-NN` (políticas), `REG-PIMS-NN` (registros) |
| Encabezado | Código, versión, fecha, elaborado / revisado / aprobado, nivel de confidencialidad |
| Historial | Tabla «Historial de versiones» obligatoria |
| Idioma y formato | Español; editable en el Sistema PIMS-UNSA; PDF firmado para la versión aprobada |

## 4. Regla de versiones

| Cambio | Versión | Ejemplo |
|---|---|---|
| Revisión general del ciclo trienal, en el año de la auditoría externa (certificación o recertificación) | **Mayor** (2.x → 3.0) | 2019 → 1.0 · 2022 → 2.0 · 2025 → 3.0 · 2028 → 4.0 |
| Revisión anual tras la auditoría interna (responsables, procesos, hallazgos) | Menor (3.0 → 3.1) | 2026 → 3.1 |
| Corrección de forma | Sin número propio; se anota en el resumen de cambios de la siguiente versión menor | Errata |

Las versiones mayores de la simulación son **1.x = 2019**, **2.x = 2022** y **3.x = 2025**. Coinciden con las ediciones ISO/IEC 27701:2019, ISO/IEC 27001:2022 e ISO/IEC 27701:2025, pero la versión mayor la marca el **ciclo de 3 años**. Cada versión obsoleta se conserva marcada como «OBSOLETO» para que la auditoría pueda comparar versiones.

**En el Sistema PIMS-UNSA** (`core_documentversion.version`, dos decimales): 1.0 → `1.00` · 3.1 → `3.10`. Detalle y limitación de la interfaz: `bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`, C6.

## 5. Aprobación, publicación y retiro (7.5.3)

| Paso | Responsable | Registro |
|---|---|---|
| Elaborar o actualizar | Propietario del documento | Borrador en el Sistema PIMS-UNSA |
| Revisar | {{CPSI / OPDP}} | Comentarios |
| Aprobar | {{Rectorado (políticas y alcance) · CPSI (procedimientos, DdA)}} | Resolución o acta |
| Publicar y notificar a los usuarios | OPDP | Notificación con constancia de lectura (Agente de Gestión de Documentos) |
| Retirar la versión anterior | OPDP | Marcado como «OBSOLETO» |

Los documentos de mayor confidencialidad se publican solo para su lista de distribución (A.3.5 y A.3.9).

## 6. Control de registros (7.5.3 y A.3.14)

Cada procedimiento define sus registros (nombre, ubicación, responsable, protección y conservación). Además, los registros que contienen IIP:

- se conservan solo mientras sea necesario para su finalidad o lo exija la ley (A.1.4.8);
- al vencer el plazo, se eliminan o se anonimizan (A.1.4.6 y A.1.4.9), y la eliminación se registra.

## 7. Documentos de origen externo (7.5.3)

| N.° | Documento | Origen | Versión / edición | Fecha de recepción | Uso | Vigente |
|---|---|---|---|---|---|---|
| EXT-01 | ISO/IEC 27701 | ISO/IEC | {{2019 / 2025}} | {{}} | Criterio del PIMS | {{}} |
| EXT-02 | ISO/IEC 27001 | ISO/IEC | {{2013 / 2022}} | {{}} | SGSI | {{}} |
| EXT-03 | ISO 19011 | ISO | {{2018 / 2026}} | {{}} | Guía de auditoría | {{}} |
| EXT-04 | ISO/IEC 42001 | ISO/IEC | 2023 | {{}} | Gobierno del uso de IA | {{}} |
| EXT-05 | Ley N.° 29733 y su reglamento | Estado peruano | {{}} | {{}} | Requisito legal | {{}} |

## 8. Lista maestra de documentos del PIMS

La usan el Agente de Gestión de Documentos (vigencia) y el Agente de Auditoría (evidencias).

| Código | Título | Versión vigente | Fecha | Propietario | Requisito ISO que evidencia | Confidencialidad | Próxima revisión |
|---|---|---|---|---|---|---|---|
| {{FOR-PIMS-03}} | {{Alcance del PIMS}} | {{3.0}} | {{}} | {{}} | 4.3 | {{}} | {{}} |

## 9. Validez y gestión del documento

Este documento es válido desde {{fecha}}. Se revisa al menos una vez al año.

Criterios de eficacia:

- documentos vencidos u obsoletos en uso;
- documentos no notificados a sus usuarios;
- registros sin control o conservados más tiempo del necesario.

{{cargo}} · {{nombre}} · {{firma}}
