# Registro de consentimientos

> **Formulario nuevo** (bloque 3: registros del Anexo A; el juego del docente no lo trae; lo usaría el grupo de Consentimiento, aquí en versión sintética).
> Base: **ISO/IEC 27701:2025, A.1.2.4** (determinar cuándo y cómo obtener el consentimiento), **A.1.2.5** (obtenerlo y registrarlo) y **A.1.3.5** (mecanismo para retirarlo); Ley N.° 29733 (consentimiento libre, previo, expreso, informado e inequívoco; por escrito para datos sensibles — detalle del reglamento por verificar).
> **Para qué sirve al Agente de Auditoría:** permite muestrear consentimientos y comprobar que cada uno tiene fecha, aviso y evidencia; un consentimiento sin evidencia es un incumplimiento de A.1.2.5.
>
> Versión poblada de demostración: SIM-PIMS-21 (2023–2026); tabla `core_consent` + `core_consenthistory`. Los mismos registros están en la BD-PIMS-UNSA (`BD-PIMS-UNSA_registros_anexo_A_PostgreSQL.sql`).

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-15 |
| Versión / fecha de corte | {{versión}} / {{AAAA-MM-DD}} |
| Responsable del registro | {{rol: unidad de protección de datos}} |
| Clasificación | Uso interno |

## Historial de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| {{x.y}} | {{AAAA-MM-DD}} | {{}} |

## 1. Resumen por tratamiento

| Activo | Tratamiento | Consentimientos | Revocados | Aviso vigente |
|---|---|---|---|---|
| {{ACT-...}} | {{}} | {{n}} | {{n}} | {{AV-..}} |

## 2. Registro

| Código | Titular (código) | Activo | Método (en línea / formulario digital / papel) | Fecha | Evidencia (archivo con huella / enlace) | Estado (otorgado / revocado + fecha) | Observaciones |
|---|---|---|---|---|---|---|---|
| C-001 | TIT-0001 | {{}} | {{}} | {{}} | {{}} | {{}} | {{}} |

## 3. Reglas

- {{Sin evidencia del otorgamiento no hay consentimiento; plazo para adjuntarla.}}
- {{El retiro se registra con fecha y motivo y detiene el tratamiento para esa finalidad.}}
- {{Revisión periódica por la unidad de protección de datos.}}
