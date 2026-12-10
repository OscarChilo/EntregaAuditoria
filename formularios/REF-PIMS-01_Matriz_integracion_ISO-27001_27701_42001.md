# Matriz de integración ISO/IEC 27001 ↔ ISO/IEC 27701 ↔ ISO/IEC 42001

> Responde a la consigna del docente: cómo se integran las tres normas (ver `InformeInformacion/DOCENTE_Relacion_ISO-27001_27701_42001.png`).
> Las tres comparten la **estructura armonizada** de los sistemas de gestión ISO: cláusulas 4 a 10 con los mismos títulos.
> Por eso se usa **una sola base común**: contexto, política, auditoría interna, revisión por la dirección y mejora.
> Sobre esa base, cada norma agrega su parte propia: seguridad, privacidad o IA.
>
> **Fuentes:**
> - ISO/IEC 27701:2025 e ISO/IEC 42001:2023: los .md de `InformeInformacion/`.
> - ISO/IEC 27001:2022: **no está en la carpeta**. Los 93 controles y su equivalencia con A.3 de 27701 se contrastaron con la BD-PIMS-UNSA (semillas heredadas del esquema de referencia GESTITEL) (`core_annexacontrol`, 2026-12-02), sin diferencias. Los números de cláusula siguen sin verificar contra la norma.
> - Los porcentajes de solapamiento son los de la imagen del docente, no un cálculo propio.

## 1. Lectura rápida

| Norma | Sistema | Qué protege | Parte propia |
|---|---|---|---|
| ISO/IEC 27001:2022 | SGSI | La información (confidencialidad, integridad, disponibilidad) | 93 controles de seguridad (Anexo A) |
| ISO/IEC 27701:2025 | PIMS | Los datos personales y a sus **titulares** | 78 controles (A.1 responsable, A.2 encargado, A.3 seguridad del tratamiento) |
| ISO/IEC 42001:2023 | SGIA | El uso responsable de la **IA** | 38 controles (A.2 a A.10); evaluación de impacto de los sistemas de IA |

Según la imagen del docente:

- **27001 ↔ 27701:** 60–70 % de solapamiento.
- **27001 ↔ 42001:** 50–60 % de documentación y procesos reutilizables.
- **Las tres:** una estructura armonizada común (política, auditoría, mejora, dirección).

## 2. Cláusulas 4 a 10: qué es común y qué es propio

| Cláusula | ISO/IEC 27001:2022 | ISO/IEC 27701:2025 | ISO/IEC 42001:2023 | Documento integrado en la UNSA | Agente del PIMS |
|---|---|---|---|---|---|
| 4.1 Contexto | Común | Común + **rol** responsable / encargado | Común + rol frente a la IA (proveedor, usuario…) | Documento de contexto único | — |
| 4.2 Partes interesadas | Común | Común + **titulares de IIP** obligatorios | Común | FOR-PIMS-02 | Consentimiento |
| 4.3 Alcance | Común | Debe **incluir el tratamiento de IIP** | Común | FOR-PIMS-03 (con interfaces) | — |
| 4.4 Sistema de gestión | Común | Común | Común | Mapa de procesos integrado | Datos y Procesos |
| 5.1 Liderazgo | Común | Común | Común | Resolución rectoral única | — |
| 5.2 Política | Política de seguridad | **Política de privacidad** | **Política de IA** | Tres políticas o una integrada con capítulos | Gestión de Documentos |
| 5.3 Roles | Común | Común (oficial de protección de datos) | Común (roles de IA) | CAP + resolución de designación | — |
| 6.1.2 Evaluación de riesgos | Riesgos de seguridad | Riesgos de privacidad, **incluidos los riesgos para los titulares** | Riesgos de IA | Metodología única con tres tipos de impacto | Riesgos |
| 6.1.3 Tratamiento / DdA | DdA de 93 controles | DdA de 78 controles (FOR-PIMS-06) | DdA de 38 controles | Una DdA por norma, con columnas de equivalencia | Riesgos |
| 6.1.4 Evaluación de impacto | — | (Control A.1.2.6, evaluación de impacto en la privacidad) | **Evaluación de impacto del sistema de IA** | Evaluación de impacto integrada: privacidad + IA | Riesgos |
| 6.2 Objetivos | Común | Común | Común | Objetivos e indicadores integrados | Indicadores |
| 6.3 Planificación de cambios | Común | Común | Común | Registro de cambios único | — |
| 7.1–7.4 Apoyo | Común | Común | Común | Plan de capacitación y comunicación único | Capacitación |
| 7.5 Información documentada | Común | Común | Común | FOR-PIMS-00 (control único) | Gestión de Documentos |
| 8.1 Operación | Común | Común | Común | Procedimientos por proceso | Datos y Procesos |
| 8.2–8.3 Riesgos en la operación | Común | Común | Común | Informe anual de riesgos | Riesgos |
| 8.4 Evaluación de impacto | — | — | **Propio de 42001** | Evaluación de impacto de cada sistema de IA (incluido el Agente de Auditoría) | — |
| 9.1 Seguimiento y medición | Común | Común | Común | Tablero de indicadores único | Indicadores |
| **9.2 Auditoría interna** | Común | Común | Común | **Un solo programa de auditoría, que puede combinar las normas (ISO 19011: auditoría combinada)** | **Auditoría** |
| 9.3 Revisión por la dirección | Común | Común | Común | Acta única (FOR-PIMS-11) con entradas por norma | Indicadores |
| 10.1 Mejora continua | Común | Común | Común | — | Acciones Correctivas |
| 10.2 No conformidad | Común | Común | Común | Registro único de no conformidades | Acciones Correctivas |

«Común» significa que la cláusula tiene el mismo texto base de la estructura armonizada, con el nombre de cada sistema. Así, un procedimiento como FOR-PIMS-10 sirve para las tres normas cambiando solo los criterios.

## 3. Controles: dónde se tocan las tres normas

### 3.1 ISO/IEC 27701 Tabla A.3 ↔ ISO/IEC 27001:2022 Anexo A

Los 29 controles de A.3 tienen **el mismo nombre** que controles de ISO/IEC 27001:2022, pero aplicados al tratamiento de IIP. La equivalencia de cada uno está en la columna «Equiv. 27001:2022» de FOR-PIMS-06.

En resumen:

- A.3.3–A.3.16 ↔ controles organizacionales 5.x;
- A.3.17–A.3.18 ↔ controles de personas 6.x;
- A.3.19–A.3.21 ↔ controles físicos 7.x;
- A.3.22–A.3.31 ↔ controles tecnológicos 8.x.

**Consecuencia práctica:** si la UNSA tuviera un SGSI, la evidencia de estos 29 controles se **reutiliza**; no hay que duplicarla.

### 3.2 ISO/IEC 42001 Anexo A ↔ ISO/IEC 27701 Anexo A (privacidad en sistemas de IA)

| ISO/IEC 42001:2023 | ISO/IEC 27701:2025 | Relación |
|---|---|---|
| A.5.2–A.5.5 Evaluación de impacto de los sistemas de IA | A.1.2.6 Evaluación de impacto en la privacidad | Una sola evaluación puede cubrir ambas si el sistema de IA trata IIP |
| A.7.2–A.7.6 Datos para sistemas de IA (adquisición, calidad, procedencia, preparación) | A.1.2.2 finalidad · A.1.4.2 limitar la recogida · A.1.4.4 exactitud y calidad · A.1.4.5 minimización | Los datos de entrenamiento o entrada con IIP deben cumplir ambas normas |
| A.8.2 Información para usuarios · A.8.5 Información para las partes interesadas | A.1.3.3 / A.1.3.4 Información para los titulares | Transparencia ante el titular |
| A.9.4 Uso previsto del sistema de IA | A.1.3.11 Toma de decisiones automatizada | Si la IA decide sobre personas, aplican los derechos del titular |
| A.10.2–A.10.3 Responsabilidades y proveedores | A.1.2.7 Contratos con encargados · A.3.10 Acuerdos con proveedores | El proveedor del modelo (p. ej., la API de Gemini) es un tercero que puede recibir datos |
| A.6.2.8 Registro de eventos del sistema de IA | A.3.25 Registro de eventos | Trazabilidad |
| A.3.3 Reporte de inquietudes | A.1.3.10 Gestión de solicitudes | Canal para que las personas reclamen |

### 3.3 Aplicación al propio proyecto

Los agentes del PIMS **son sistemas de IA**, así que la 42001 se aplica a ellos mismos. Lo que ya cumple el Agente de Auditoría está en FOR-PIMS-10 §9:

- uso previsto;
- revisión humana;
- registro de ejecuciones;
- solo datos sintéticos o públicos;
- medición de la precisión.

Lo que falta: la evaluación de impacto del sistema de IA (42001 6.1.4 / A.5) del agente. Sería una página.

## 4. Correspondencia entre ediciones (para la línea de tiempo 2019–2026)

| Edición | Estructura del Anexo de controles | Cómo pasar a 27701:2025 |
|---|---|---|
| ISO/IEC 27701:2019 | Extensión de ISO/IEC 27001:2013. Cláusulas 5–8 agregan requisitos a 27001/27002. Anexo A: **A.7.x.y** (responsable, 31). Anexo B: **B.8.x.y** (encargado, 18). Seguridad: cláusula 6 (sobre 27002:2013). | A.7.g.n → **A.1.g.(n+1)** · B.8.g.n → **A.2.g.(n+1)** (deducido; verificar en el PDF) · cláusula 6.x → **A.3.x** (Anexo F, Tabla F.1) |
| ISO/IEC 27001:2013 → 2022 | 114 → 93 controles; 4 temas (5 organizacionales, 6 personas, 7 físicos, 8 tecnológicos) | Columna «Equiv. 27001:2022» de FOR-PIMS-06 |
| ISO/IEC 27701:2025 | **Norma independiente**: incorpora las cláusulas 4–10 completas. Anexo A: A.1 (31) · A.2 (18) · A.3 (29) = 78 | Edición vigente |

## 5. Línea de tiempo normativa (base para el paso D)

| Año | Hecho | Fuente / estado |
|---|---|---|
| 2011 | Ley N.° 29733, Ley de Protección de Datos Personales | Por verificar la fecha exacta |
| 2013 | Reglamento, D.S. N.° 003-2013-JUS · ISO/IEC 27001:2013 | 27001:2013 confirmado (formularios de la carpeta) |
| 2018 | ISO 19011:2018 (edición anterior de la guía de auditoría) | Conocimiento general; verificar |
| **2019** | **ISO/IEC 27701:2019, primera edición** → versión 1.x de los documentos de la UNSA | Confirmado por el Anexo F de 27701:2025 |
| **2022** | **ISO/IEC 27001:2022** → versión 2.x (transición del SGSI) | Conocimiento general; verificar |
| 2023 | ISO/IEC 42001:2023 (primer sistema de gestión de IA) | Confirmado (PDF en la carpeta) |
| 2024–2025 | Nuevo reglamento de la Ley N.° 29733 ({{D.S. N.° 016-2024-JUS}}) | **Por verificar** el número y la fecha de entrada en vigor |
| **2025** | **ISO/IEC 27701:2025, segunda edición (2025-10)** → versión 3.x | Confirmado (portada del PDF) |
| 2026 | ISO 19011:2026 · Agente de Auditoría con IA (proyecto) | Confirmado (PDF en la carpeta) |
