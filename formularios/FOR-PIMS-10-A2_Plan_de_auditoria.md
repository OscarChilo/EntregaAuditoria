# Apéndice 2 — Plan de auditoría

> **Formulario nuevo.** Los formularios de ISO 27001:2013 no traen un plan para cada auditoría, y ISO 19011:2026 6.3.2.2 lo pide.
> Sus campos coinciden con la tabla `core_audit` del Sistema PIMS-UNSA y con el archivo `simulacion/plan_AUD-2026-001.json` que usa el agente.

| Campo | Valor | Campo en el Sistema PIMS-UNSA / JSON |
|---|---|---|
| Código | {{AUD-AAAA-NNN}} | `codigo` |
| Tipo | {{I interna / E externa}} | `tipo` |
| Nombre | {{Auditoría interna del PIMS AAAA}} | `nombre` |
| Estado | {{P planificada / R en curso / C cerrada}} | `estado` |

## 1. Objetivos (19011 6.3.2.2 a)

{{p. ej.: Verificar la conformidad del PIMS con ISO/IEC 27701:2025 antes de la revisión por la dirección; verificar el cierre de las no conformidades de AUD-AAAA-001.}} → `objetivo`

## 2. Alcance (19011 6.3.2.2 b)

| Elemento | Contenido |
|---|---|
| Procesos | {{admisión, matrícula, bienestar, personal, biblioteca, bolsa de trabajo, Centro de Idiomas}} |
| Unidades orgánicas | {{según el organigrama de la UNSA}} |
| Rol de la UNSA | {{Responsable (Tabla A.1) / Encargado (Tabla A.2) / ambos}} |
| Cláusulas y controles | {{cl. 4–10 + Anexo A completo / selección}} → `anexo_a` |
| Exclusiones de esta auditoría | {{}} |

→ `alcance`

## 3. Criterios (19011 6.3.2.2 c)

- {{ISO/IEC 27701:2025 (o la edición vigente en el año)}}
- {{Ley N.° 29733 y su reglamento vigente}}
- {{Documentos internos del PIMS: SIM-PIMS-01 a 14 / versión del año}}
- {{Declaración de aplicabilidad FOR-PIMS-06, versión …}}

→ `criterios`

## 4. Fechas, lugares y agenda (19011 6.3.2.2 d)

| Fecha | Hora | Actividad | Lugar (físico / virtual) | Participantes |
|---|---|---|---|---|
| {{}} | {{}} | Reunión de apertura | {{}} | {{}} |
| {{}} | {{}} | Revisión documental (asistida por el Agente de Auditoría) | Virtual | Equipo auditor |
| {{}} | {{}} | Entrevista: {{proceso}} | {{}} | {{dueño de proceso}} |
| {{}} | {{}} | Reunión del equipo auditor | {{}} | Equipo auditor |
| {{}} | {{}} | Reunión de cierre | {{}} | {{}} |

Inicio: {{AAAA-MM-DD}} → `inicio` · Fin: {{AAAA-MM-DD}} → `fin`

## 5. Métodos y muestreo (19011 6.3.2.2 f y Anexo A.6)

| Método | Aplicación | Muestra |
|---|---|---|
| Revisión documental | Todos los documentos del alcance | 100 % |
| Muestreo de registros | {{solicitudes ARCO-P, consentimientos, incidentes}} | {{n de N; criterio de selección}} |
| Entrevistas | {{dueños de proceso}} | {{}} |
| Agente de Auditoría | Propuesta de resultados por requisito, con cita | Revisión humana del 100 % de los N, O, M y «Sin evidencia» |

## 6. Equipo auditor y roles (19011 6.3.2.2 g)

| Rol | Nombre | Unidad | Declaración de imparcialidad |
|---|---|---|---|
| Auditor líder | {{}} | {{}} | {{Sí}} → `auditor_lider` |
| Auditor | {{}} | {{}} | {{Sí}} → `equipo` |
| Operador del Agente de Auditoría | {{}} | {{}} | — |
| Guía / observador | {{}} | {{}} | — |

## 7. Recursos y riesgos de la auditoría (19011 6.3.2.1 y 6.3.2.2 h)

| Riesgo para la auditoría o para el auditado | Medida |
|---|---|
| {{Documentos no entregados a tiempo}} | {{}} |
| {{Exposición de datos personales durante el muestreo}} | Revisar en sitio; no copiar datos; usar el agente solo con documentos públicos o sintéticos |

## 8. Hallazgos anteriores por verificar (19011 6.7)

| Código del hallazgo | Auditoría de origen | Clase | Estado declarado por el auditado |
|---|---|---|---|
| {{HAL-AAAA-NNN}} | {{AUD-AAAA-001}} | {{N/O/M}} | {{}} |

## 9. Aprobación

| | Nombre | Fecha | Firma |
|---|---|---|---|
| Elaboró (auditor líder) | {{}} | {{}} | {{}} |
| Aprobó (responsable del programa) | {{}} | {{}} | {{}} |
| Destinatarios del informe | {{CPSI y dueños de proceso}} → `destinatarios` | | |
