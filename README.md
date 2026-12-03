# Agente de Auditoría del PIMS-UNSA

Aplicación con IA para la gestión de privacidad según **ISO/IEC 27701:2025**:

- **Evaluar política:** revisa una política de privacidad publicada frente a los 78 controles del Anexo A e identifica posibles vacíos documentales, con cita y página de cada evidencia (skill SK-01).
- **Auditoría:** el agente de evidencias y auditoría verifica los documentos del PIMS frente a las cláusulas 4–10 y los 78 controles del Anexo A, propone hallazgos (N / O / M) y planes de acción en el formato del módulo Auditorías del Sistema PIMS-UNSA, y redacta las conclusiones del informe (skills SK-02 a SK-04). El equipo registra su revisión de cada hallazgo.
- **Chat:** preguntas sobre una ejecución guardada, con citas verificadas automáticamente.

Modelo: `gemini-3.5-flash-lite` (API de Gemini, nivel gratuito). Los resultados son **propuestas que el equipo auditor revisa**: no certifican cumplimiento.

## Estructura

```
app.py                     interfaz web (Streamlit)
requirements.txt           dependencias
.streamlit/                configuración y ejemplo de secretos (la clave nunca va al repositorio)
conexion/                  conexión con Gemini y modelos configurables
motor/                     SK-01: lectura, armado del mensaje, verificación y reporte
agente/                    agente de auditoría: alcance, lotes, verificación, salidas, medición y chat
skill/sk01 … sk04, comun/  skills (instrucciones, criterios, formatos) y catálogos ISO (paráfrasis)
asistente/                 identidad del PIMS Privacy Assistant
formatos_salida_agente/    formatos de salida del agente (columnas del módulo Auditorías del Sistema PIMS-UNSA)
formularios/               formularios FOR-PIMS-nn (sin poblar) y documentos de referencia REF-PIMS-nn
bd_pims_unsa/              base de datos del PIMS de la UNSA (BD-PIMS-UNSA): esquema, semillas y convenciones de registro
simulacion/                documentos sintéticos SIM-PIMS-nn, plan de auditoría y clave de prueba
politicas/                 políticas públicas reales de la UNSA (prefijo UNSA_REAL_)
resultados/, resultados_agente/   ejecuciones guardadas para demostración
docs/                      diseño del agente, uso local y despliegue en la nube
```

## Cobertura normativa

| Parte de ISO/IEC 27701:2025 | Catálogo | Comprobación humana |
|---|---|---|
| Cláusulas 4–10 (30 requisitos) | `skill/comun/clausulas_iso27701.md` | 4 de 4 |
| Anexo A, Tabla A.1 (31) y guías seleccionadas del Anexo B | `skill/sk01/catalogo_iso27701.md` | 18 de 18 |
| Anexo A, Tablas A.2 (18) y A.3 (29) | `skill/comun/anexo_a_tablas_a2_a3.md` | 2 de 2 (V-23, V-24) |
| Elementos verificables de los controles | `skill/sk01/elementos.md` y los catálogos anteriores | Revisados por el equipo (ver `docs/registro_revision_humana.md`) |

No se cubren las cláusulas 1–3 ni los Anexos C–F; el Anexo B está cubierto solo en las guías seleccionadas de B.1.

## Agente v0.5: lectura de la BD-PIMS-UNSA (paso E)

Cuando el código de la auditoría del plan está registrado en la BD-PIMS-UNSA (`bd_pims_unsa/`), el agente además lee los registros de los demás agentes. Sin la BD (p. ej., con documentos subidos) funciona como la v0.4.1.

| Módulo | Qué hace | Usa IA |
|---|---|---|
| `agente/bd.py` | Lee los volcados SQL de la BD-PIMS-UNSA sin PostgreSQL; deriva el estado de cada hallazgo (C5); nunca lee la clave ni el módulo de datos de la simulación | No |
| `agente/seguimiento.py` | Verifica los hallazgos de auditorías anteriores (ISO 19011 6.7): acción abierta en plazo → [EN PLAZO]; vencida → [NO EFICAZ]; cerrada → la evalúa SK-02 con los documentos vigentes (`skill/sk02/seguimiento.md`). Un seguimiento no eficaz reabre el hallazgo | Solo para las acciones cerradas (1 llamada) |
| `agente/versiones.py` | Compara cada documento con su versión anterior registrada y pasa a SK-02 el texto eliminado como contexto, para reconocer regresiones (`skill/sk02/criterios.md` §7) | No |
| `agente/programa.py` | Programa plurianual basado en riesgos: auditorías 2019–2026, hallazgos recurrentes, priorización de procesos por riesgos, incidentes y hallazgos abiertos, y propuesta hasta la próxima recertificación | No |
| `agente/salidas.py` | Códigos `HAL-AAAA-NNN`, `seguimiento.md`, `carga_BD-PIMS-UNSA.sql` (C2–C8, sin nombres de personas) y, en el informe, el uso de IA según ISO/IEC 42001 | No |

Salidas nuevas de cada ejecución: `seguimiento.md/.csv`, `comparacion_versiones.md`, `programa_auditoria.md` y `carga_BD-PIMS-UNSA.sql` (se carga después de la revisión del equipo, encima de las tres capas de `bd_pims_unsa/`).

## Uso en Windows

En VS Code, abra esta carpeta y use una terminal **PowerShell**.

Crear el entorno e instalar (una vez):

```powershell
py -3.13 -m venv .venv
```

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Si pip falla con `CERTIFICATE_VERIFY_FAILED` (pasa cuando un antivirus inspecciona las conexiones HTTPS), use el almacén de certificados de Windows: agregue `--use-feature=truststore` al comando anterior. Probado con Python 3.12 y 3.13.

Clave de Gemini (variable de entorno; en esta computadora ya existe a nivel de sistema):

```powershell
$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable("GEMINI_API_KEY", "Machine"); $env:PYTHONIOENCODING = "utf-8"
```

Iniciar la aplicación (se abre en `http://localhost:8501`):

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Sin clave, la aplicación permite revisar las ejecuciones guardadas, pero no ejecutar evaluaciones nuevas.

### Comandos sin interfaz

```powershell
.\.venv\Scripts\python.exe -m motor.evaluar "politicas\UNSA_REAL_Politica_de_privacidad_sitio_web_institucional.pdf" --fuente "https://www.unsa.edu.pe/servicios/politica-proteccion-datos.html"
```

```powershell
.\.venv\Scripts\python.exe -m agente.auditar simulacion\plan_AUD-2026-001.json simulacion\documentos
```

```powershell
.\.venv\Scripts\python.exe -m agente.auditar simulacion\plan_AUD-2026-001.json simulacion\documentos --seco
```

(`--seco` prepara las llamadas sin enviarlas a Gemini.)

```powershell
.\.venv\Scripts\python.exe -m agente.programa --fecha 2026-11-09 --salida programa_auditoria.md
```

(programa plurianual calculado con la BD-PIMS-UNSA, sin Gemini.)

## Publicar en la nube

Ver `docs/despliegue_nube.md` (Streamlit Community Cloud, gratuito). La clave y la contraseña de la aplicación se configuran como secretos de la plataforma.

## Cuota y datos

- Evaluar una política: 1 solicitud · Auditoría completa: de 13 a 16 (9 lotes, seguimiento de hallazgos anteriores, segunda pasada, hallazgos y conclusiones) · Chat: 1 por pregunta.
- En el nivel gratuito, Google puede usar el contenido enviado: envíe solo documentos públicos o de prueba y oculte los nombres de personas.

## Resultados de las pruebas

`resultados_agente/README.md` resume las siete ejecuciones del agente sobre el conjunto de prueba. La versión de referencia de esta entrega es el **agente v0.4.1** (ejecución 7, `resultados_agente/ejecucion7_20261105-195436_AUD-2026-001`):

| Ejecución | Agente | Vacíos sembrados detectados | Posibles falsos positivos | Hallazgos redactados |
|---|---|---|---|---|
| 3 | v0.2 | 7 de 13 | 21 | 29 (agrupados) |
| 5 | v0.3.1 | 8 de 13 | 15 | 10 de 24 resultados N/O |
| **7** | **v0.4.1** | **8 de 13** | 22 | **34 de 34** resultados N/O/M |

Mejoras de la v0.4.1 sobre la v0.2:
- **Segunda pasada:** el modelo revisa las filas que el verificador observó.
- **Resultado ajustado:** un «Conforme» apoyado en citas que no están en el documento se recalcula como falta.
- **Citas aproximadas toleradas.**
- **Regla de ausencia total:** si ningún documento trata un control, el resultado es «Sin evidencia».
- **SK-03 v0.2:** un hallazgo y su plan de acción por cada resultado N/O/M, en JSON con esquema fijo.

La lista de verificación marca con una **alerta** los resultados que el revisor debe comprobar. Los posibles falsos positivos son propuestas que el equipo auditor revisa: algunos pueden ser problemas reales que el conjunto de prueba no previó.
