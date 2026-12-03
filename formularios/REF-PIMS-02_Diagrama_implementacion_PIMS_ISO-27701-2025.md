# Diagrama del proceso de implementación del PIMS — ISO/IEC 27701:2025

> **Adaptación** del «Diagrama del proceso de implementación de la norma ISO 27001:2013» (27001Academy, © 2013 EPPS Services Ltd.) que entregó el docente:
> - `InformeInformacion/GESTITEL_Referencia_BD_PIMS/DUPLICADO_DOCENTE_Diagrama_implementacion_ISO-IEC-27001-2013_ES.pdf`;
> - es el mismo diagrama que `DOCENTE_Formularios_ISO-IEC-27001-2013/DOCENTE_Diagrama_implementacion_ISO-IEC-27001-2013_ES.pdf`, cuya transcripción está en el `.md` de esa carpeta.
>
> **Cambios respecto del original:**
> 1. SGSI → **PIMS**, con las cláusulas 4–10 y el Anexo A (A.1 / A.2 / A.3) de **27701:2025**, que ya es una norma independiente.
> 2. Se agregan los pasos propios de la privacidad: rol responsable/encargado, inventario de tratamientos, evaluación de impacto y derechos de los titulares.
> 3. Cada paso indica su **formulario FOR-PIMS**, la **tabla de la BD-PIMS-UNSA** donde queda el registro y el **agente** que lo mantiene, porque los agentes trabajan sobre la base de datos del PIMS y no solo sobre documentos.
> 4. La certificación externa (pasos 15–16 del original) queda fuera del alcance: el agente no certifica.

## 1. Diagrama

```mermaid
flowchart TD
    COM["Comunicación con partes interesadas y titulares (7.4) — registros"]:::lat
    SUP["Seguimiento y medición (9.1) — core_dashboardtarget / snapshot"]:::lat
    P1["1. Apoyo de la dirección (5.1)"] --> P2["2. Proyecto y recursos (7.1)"]
    P2 --> P3["3. Requisitos: partes interesadas, titulares, Ley 29733 (4.2)"]
    P3 --> P4["4. Rol, alcance, política, roles y objetivos (4.1, 4.3, 5.2, 5.3, 6.2)"]
    P4 --> P5["5. Procedimientos de apoyo: documentos, auditoría, no conformidades (7.5, 9.2, 10.2)"]
    P5 --> P6["6. Inventario de tratamientos de IIP (A.1.2.9 / 8.1)"]
    P6 --> P7["7. Metodología de riesgos de privacidad (6.1.2)"]
    P7 --> P8["8. Evaluación de riesgos y de impacto en la privacidad (6.1.2, 8.2, A.1.2.6)"]
    P8 --> P9["9. Declaración de aplicabilidad A.1 / A.2 / A.3 (6.1.3)"]
    P9 --> P10["10. Plan de tratamiento y riesgos residuales (6.1.3, 8.3)"]
    P10 --> P11["11. Implementar controles y derechos de titulares (8.1, A.1.3)"]
    P11 --> P12["12. Capacitación y concienciación (7.2, 7.3)"]
    P12 --> P13["13. Operar el PIMS: incidentes, ARCO-P, consentimientos (8)"]
    P13 --> P14["14. AUDITORÍA INTERNA (9.2 + ISO 19011:2026)"]:::aud
    P14 --> P15["15. Revisión por la dirección (9.3)"]
    P15 --> P16["16. No conformidad y acción correctiva (10.2)"]
    P16 -.->|siguiente ciclo anual| P14
    SUP -.-> P15
    classDef aud fill:#1f6feb,color:#fff,stroke:#0b3d91;
    classDef lat fill:#eee,stroke:#999,color:#333;
```

Las barras laterales del original se mantienen como procesos transversales:
- **Comunicación** (7.4): incluye a los titulares de IIP.
- **Seguimiento y medición** (9.1).

## 2. Pasos, registros y responsables

| N.° | Paso (27701:2025) | Origen en el diagrama 2013 | Documento / formulario | Registro en la BD-PIMS-UNSA | Agente |
|---|---|---|---|---|---|
| 1 | Obtener el apoyo de la dirección (5.1) | 1 | Resolución rectoral (simulada) | `core_document` | Gestión de Documentos |
| 2 | Proyecto y recursos (7.1) — opcional | 2 | (form. 01, no adaptado) | — | — |
| 3 | Identificar requisitos: partes interesadas, **titulares**, Ley N.° 29733 y reglamento (4.2) | 3 | FOR-PIMS-02 | `core_annexacontrol.law_29733_articles` (referencia legal por control) | Consentimiento (titulares) |
| 4 | Definir el **rol** (responsable / encargado, 4.1), el alcance (4.3), la política de privacidad (5.2), los roles (5.3) y los objetivos (6.2) | 4 | FOR-PIMS-03 · política · CAP sintético | `core_document` · `core_userprofile` / `core_roleprofile` · `core_dashboardtarget` | Gestión de Documentos · Indicadores |
| 5 | Procedimientos de apoyo: control de documentos, auditoría interna, no conformidades (7.5, 9.2, 10.2) | 5 | FOR-PIMS-00 · FOR-PIMS-10 | `core_document` / `core_documentversion` | Gestión de Documentos · **Auditoría** |
| 6 | **Nuevo:** inventario de tratamientos de IIP y procesos (A.1.2.9 registros relacionados con el tratamiento; 8.1) | — | SIM-PIMS (registro de tratamientos) | `core_process` · `core_asset` · `core_personaldataoperation` | Datos y Procesos |
| 7 | Metodología de riesgos de privacidad, con **riesgos para los titulares** (6.1.2) | 6 | (form. 05, no adaptado) | `core_evaluationmatrix` · `core_matrixlevel` · `core_riskrange` | Riesgos |
| 8 | Evaluar los riesgos y el **impacto en la privacidad** (6.1.2, 8.2; A.1.2.6) | 7 | Informe de riesgos · EIPD | `core_riskperiod` · `core_riskevaluation` · `core_personaldataimpactassessment` | Riesgos |
| 9 | Declaración de aplicabilidad con A.1 / A.2 / A.3 (6.1.3) | 8 | **FOR-PIMS-06** | `core_annexacontrol` · `core_gapannexaassessment` | Riesgos |
| 10 | Plan de tratamiento y aceptación de riesgos residuales (6.1.3, 8.3) | 9 | (form. 07, no adaptado) · FOR-PIMS-06 §6 | `core_riskcontrol` · `core_risktreatment` · `core_risktreatmentactivity` | Riesgos |
| 11 | Implementar los controles, incluidos los **derechos de los titulares** (8.1; A.1.3) | 10 | Procedimientos SIM-PIMS | `core_gaprequirement` (nivel de madurez) · `core_consent` · `core_arcorequest` | Datos y Procesos · Consentimiento |
| 12 | Capacitación y concienciación (7.2, 7.3) | 11 | (form. 09, no adaptado) | `core_training` · `core_trainingassignment` · `core_certificate` | Capacitación |
| 13 | Operar el PIMS: incidentes, solicitudes ARCO-P, consentimientos (cl. 8) | 12 | Registros operativos | `core_incident` · `core_arcorequest` · `core_consent` · `core_securitylog` | Incidentes · Consentimiento |
| **14** | **Auditoría interna** (9.2; ISO 19011:2026: programa → plan → lista → evidencias → hallazgos → informe) | 13 | **FOR-PIMS-10, A1–A5** | **`core_audit` · `core_auditchecklistitem` · `core_auditfinding` · `core_auditactionplan`** | **Auditoría** |
| 15 | Revisión por la dirección (9.3) | 14 | FOR-PIMS-11 | `core_dashboardsnapshot` (foto mensual) | Indicadores (con entradas de Auditoría) |
| 16 | No conformidad y acción correctiva (10.2) → **ciclo anual** que vuelve al paso 14 | 13 (medidas correctivas) | FOR-PIMS-10-A5 | `core_auditactionplan` (`status`, `progress`, `closed_at`) | Acciones Correctivas |
| — | Certificación externa, fases 1 y 2 | 15–16 | — | `core_audit.audit_type = E` (si se simulara) | Fuera del alcance |

## 3. Lectura para el Agente de Auditoría

- **Actúa en el paso 14.**
  - **Lee** los registros que dejan los pasos 3–13 como evidencia: documentos, DdA, riesgos, tratamientos, incidentes, ARCO-P, capacitación.
  - **Escribe** sus propuestas en las cuatro tablas `core_audit*`.
- **Entrega** las no conformidades al paso 16 y las métricas al paso 15.
- **En 2019–2026 el ciclo 14 → 15 → 16 → 14 se repite cada año.** La auditoría de cada año verifica el cierre de las acciones del año anterior (19011 6.7; FOR-PIMS-10-A5).
- **Evidencia de cada paso:** si un paso no dejó registro en la BD-PIMS-UNSA ni documento vigente, es **evidencia de un posible hallazgo**. Por ejemplo, la falta de una EIPD en el paso 8 afecta a A.1.2.6.
