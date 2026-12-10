# Guion de demostración (12–13 minutos)

**Antes de empezar:** abrir la aplicación (local: `.\.venv\Scripts\python.exe -m streamlit run app.py`; o el enlace de Streamlit Cloud) y comprobar que no aparece el aviso «No hay clave». Tener a mano la carpeta `simulacion/documentos/`.

| Min. | Qué mostrar | Qué decir | Cuota |
|---|---|---|---|
| 0–1 | **Inicio** y **Acerca de** | Indicadores de la auditoría seleccionada y seguimiento de 2025. Qué hace la herramienta, sobre qué norma (ISO/IEC 27701:2025, integrada con 27001 y 42001) y que sus resultados son propuestas que el equipo revisa | 0 |
| 1–2 | **Evaluar política** → evaluación guardada de la política real de la UNSA | Es lo único que trabaja sobre un documento real. Conteo por estado; en **Matriz de controles**, filtrar «Cumple parcialmente»: criterio ISO, cita literal y recomendación (p. ej., A.1.3.9: no explica cómo pedir una copia de los datos). En **Información al titular**, qué informa la política | 0 |
| 2–5 | **Ejecutar auditoría** (etapas de la Ejecución 19, la primera del menú lateral) y **Resultados** | Las nueve etapas con producto guardado y las 17 solicitudes a Gemini. 108 requisitos (cláusulas 4–10 y 78 controles del Anexo A) sobre 28 documentos SIM-PIMS y los registros de la BD-PIMS-UNSA. Filtrar «solo filas con alerta». Mostrar las pestañas **Pruebas sobre registros** (RG-01 a RG-09, sin IA, sin datos personales), **Seguimiento** (hallazgos de 2025: en plazo, no eficaz, reabiertos) y **Cambios entre versiones** (regresiones de la v3.1) | 0 |
| 5–6 | **Revisión del equipo** | Hallazgos N / O / M; en **Detalle por hallazgo**, la evidencia citada y el requisito. Marcar uno «Confirmado», otro «Reclasificado a O» y otro «Descartado» (sin motivo no se guarda), y guardar: esa es la revisión humana, que queda en **Historial de decisiones** | 0 |
| 6–8 | **Informes y formularios → Formularios del PIMS** | Primero el **borrador** de FOR-PIMS-10-A4: el informe que exige nuestro procedimiento, lleno por el agente y con la firma pendiente. Después la versión **revisada**: el descartado desapareció, el reclasificado cambió y el estado dice si está listo para firmar. Mostrar también A3 (lista con preguntas y aplicabilidad según la declaración) y A5 (seguimiento entre auditorías) | 0 |
| 8–9 | **Resultados → Precisión del agente** | 17 vacíos sembrados; en el paso F, 13 de 17 detectados en promedio en 3 ejecuciones (`docs/medicion_paso_F.md`). Por qué no es un auditor autónomo: falsos positivos y vacíos que no ve (S-10, S-14) | 0 |
| 9–11 | **Asistente**: «Prepárame un resumen para el Rector» y «Revisa la competencia e imparcialidad del equipo auditor» | El asistente toma los destinatarios de la BD y no envía nada sin aprobación. Hallazgo: 2 de los 3 auditores son de la OPDP, el área auditada | 2–4 |
| 11–12 | **Chat**: «¿Por qué 7.2 es una no conformidad?» | Respuesta con cita literal verificada | 1 |
| 12–13 | Cierre | Ciclo completo: evidencias y registros → lista → hallazgos → revisión humana → formularios FOR-PIMS → carga en la BD (`carga_BD-PIMS-UNSA.sql`) → Acciones Correctivas. Límites y próximos pasos | 0 |

**Si falla la conexión:** todo lo marcado con cuota 0 funciona sin internet a Gemini (las ejecuciones guardadas están en el repositorio).

**No ejecutar una auditoría nueva en vivo:** tarda de 6 a 8 minutos y usa unas 17 solicitudes y ≈ 1 millón de tokens. Mostrar la ejecución guardada.
