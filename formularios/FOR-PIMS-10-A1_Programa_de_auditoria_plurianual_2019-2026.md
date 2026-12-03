# Apéndice 1 — Programa de auditoría interna del PIMS

> **Formulario adaptado** de `Apendice_1_Programa_anual_de_auditoria_interna_ES.docx` (ISO 27001:2013).
> Base: ISO/IEC 27701:2025 9.2.2 · ISO 19011:2026 5.2 a 5.7.
> **Cambios respecto del original:**
> - el programa pasa de anual a **plurianual (2019–2026)**, con un desglose anual;
> - se agregan los objetivos, los riesgos del programa y los criterios de priorización;
> - la columna «Criterios» indica la **edición de la norma vigente** en cada año.

| Campo | Valor |
|---|---|
| Código | FOR-PIMS-10-A1 |
| Versión / fecha | {{versión}} / {{AAAA-MM-DD}} |
| Periodo del programa | {{2019-01-01}} a {{2026-12-31}} |
| Responsable del programa | {{rol: Jefe de la OPDP}} |
| Aprobado por | {{CPSI — acta N.°}} |

## 1. Objetivos del programa (19011 5.2)

| N.° | Objetivo | Relación con los objetivos de privacidad (27701 6.2) |
|---|---|---|
| OP-1 | Verificar la conformidad del PIMS con la edición vigente de ISO/IEC 27701 y con la Ley N.° 29733 | {{OBJ-…}} |
| OP-2 | Verificar el cierre y la eficacia de las no conformidades de auditorías anteriores | {{OBJ-…}} |
| OP-3 | Dar a la revisión por la dirección información confiable sobre el desempeño del PIMS | {{OBJ-…}} |
| OP-4 | Acompañar las transiciones normativas: ISO/IEC 27001:2022 (2022–2025), ISO/IEC 27701:2025 y el nuevo reglamento de la Ley N.° 29733 | {{OBJ-…}} |

## 2. Riesgos y oportunidades del programa (19011 5.3)

| Riesgo / oportunidad | Efecto | Tratamiento |
|---|---|---|
| Falta de auditores independientes de la OPDP | Pérdida de imparcialidad | Auditores de otras unidades o externos (FOR-PIMS-10 §5) |
| Documentos desactualizados o sin control de versiones | Evidencia no confiable | Coordinación con el Agente de Gestión de Documentos |
| Cambio de edición de la norma durante el periodo | Criterios mal aplicados | Indicar la edición en cada auditoría (§4) |
| Uso del Agente de Auditoría | Ahorro de tiempo (oportunidad) / falsos positivos (riesgo) | Revisión humana obligatoria; medición de la precisión |

## 3. Criterios de priorización (27701 9.2.2)

Cada proceso del alcance recibe una prioridad **Alta / Media / Baja** según:

1. la sensibilidad de los datos (salud, datos socioeconómicos, menores de edad → Alta);
2. los riesgos de privacidad altos del periodo (Agente de Riesgos);
3. los incidentes del periodo (Agente de Incidentes);
4. las no conformidades abiertas de auditorías anteriores;
5. los cambios del proceso o de la normativa.

Los procesos de prioridad Alta se auditan todos los años; los de prioridad Media, al menos cada 2 años; los de prioridad Baja, al menos cada 3 años.

## 4. Programa plurianual

| Año | Código de auditoría | Criterios (edición vigente) | Guía de auditoría | Alcance principal | Método | Auditor líder | Estado |
|---|---|---|---|---|---|---|---|
| 2019 | AUD-2019-001 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013; Ley N.° 29733 y D.S. N.° 003-2013-JUS | ISO 19011:2018 | {{}} | Documental + entrevistas | {{}} | {{P/R/C}} |
| 2020 | AUD-2020-001 | Ídem 2019 | ISO 19011:2018 | {{}} | {{Remota (contexto 2020)}} | {{}} | {{}} |
| 2021 | AUD-2021-001 | Ídem 2019 | ISO 19011:2018 | {{}} | {{}} | {{}} | {{}} |
| 2022 | AUD-2022-001 | ISO/IEC 27701:2019 + ISO/IEC 27001:2013 (la edición 2022 se publica en 2022-10) | ISO 19011:2018 | {{}} | {{}} | {{}} | {{}} |
| 2023 | AUD-2023-001 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022 (transición) | ISO 19011:2018 | {{}} | {{}} | {{}} | {{}} |
| 2024 | AUD-2024-001 | Ídem 2022 | ISO 19011:2018 | {{}} | {{}} | {{}} | {{}} |
| 2025 | AUD-2025-001 | ISO/IEC 27701:2019 + ISO/IEC 27001:2022; Ley N.° 29733 y **D.S. N.° 016-2024-JUS** (vigente desde 2025-03-30). ISO/IEC 27701:2025 se publica en 2025-10: la auditoría externa AUD-2025-002 solo verifica el plan de transición | ISO 19011:2018 | {{}} | {{}} | {{}} | {{}} |
| 2026 | AUD-2026-001 | ISO/IEC 27701:2025 (78 controles del Anexo A) | ISO 19011:2026 | Alcance completo (SIM-PIMS-01) | Documental + Agente de Auditoría | {{}} | {{}} |

> Fechas verificadas (2026-12-02): ISO/IEC 27701:2019 (2019-08), ISO/IEC 27001:2022 (2022-10), ISO/IEC 27701:2025 (2025-10), ISO 19011:2026 (2026-05), D.S. N.° 016-2024-JUS (vigente desde 2025-03-30). Los valores poblados de este programa están en `bd_pims_unsa/simulacion_2019_2026_datos.py`.

### 4.1 Auditorías externas del ciclo trienal (insumo, no las realiza el agente)

| Año | Código | Tipo (`audit_type`) | Hecho | Versión mayor de los documentos |
|---|---|---|---|---|
| 2019 | AUD-2019-002 | E | Certificación inicial {{simulada}} | 1.0 |
| 2022 | AUD-2022-002 | E | Recertificación {{simulada}} | 2.0 |
| 2025 | AUD-2025-002 | E | Recertificación {{simulada}} | 3.0 |
| 2028 | — | E | Próxima recertificación (fuera de la simulación) | 4.0 |

Los hallazgos externos (`HAL-AAAA-E01`…) se siguen en las auditorías internas igual que los propios (`bd_pims_unsa/BD-PIMS-UNSA_Convenciones_de_registro_de_auditoria.md`, C1, C5 y C6). La duración del ciclo de 3 años está {{por verificar}} (ISO/IEC 17021-1, que no está en la carpeta).

## 5. Desglose anual (una tabla por año)

**Año {{AAAA}}** — periodo del {{fecha}} al {{fecha}}

| Periodo de la auditoría | Alcance (procesos / unidades / cláusulas) | Prioridad | Criterios | Método | Auditores (líder) | Registro de ejecución (fecha real, código, informe) |
|---|---|---|---|---|---|---|
| {{}} | {{}} | {{A/M/B}} | {{}} | {{}} | {{}} | {{}} |

## 6. Recursos (19011 5.4.4)

| Recurso | Detalle |
|---|---|
| Horas-auditor por año | {{}} |
| Presupuesto (capacitación de auditores, auditor externo) | {{S/ …}} |
| Herramientas | Sistema PIMS-UNSA (módulo Auditorías) · Agente de Auditoría (Gemini, nivel gratuito) |

## 7. Seguimiento del programa (19011 5.6) — se completa al cierre de cada año

| Año | Auditorías planificadas / realizadas | N / O / M | N cerradas en plazo | Cambios para el año siguiente |
|---|---|---|---|---|
| {{AAAA}} | {{}} | {{}} | {{}} | {{}} |

{{cargo}} · {{nombre}} · {{firma}}
