# Agente de Auditoría del PIMS-UNSA

Aplicación con IA para la gestión de privacidad según **ISO/IEC 27701:2025**:

- **Evaluar política:** revisa una política de privacidad publicada frente a los 78 controles del Anexo A e identifica posibles vacíos documentales, con cita y página de cada evidencia (skill SK-01).
- **Auditoría:** el agente de evidencias y auditoría verifica los documentos del PIMS frente a las cláusulas 4–10 y los 78 controles del Anexo A, propone hallazgos (N / O / M) y planes de acción en el formato del módulo Auditorías del Sistema PIMS-UNSA, y redacta las conclusiones del informe (skills SK-02 a SK-04). El equipo registra su revisión de cada hallazgo.
- **Chat:** preguntas sobre una ejecución guardada, con citas verificadas automáticamente.
- **Asistente del auditor (v0.6):** el auditor da una instrucción («cita a los implicados mañana a las 10 en…») y el asistente prepara un correo distinto para cada responsable según su situación (advertencia, atención, felicitación), recordatorios de planes de acción, solicitudes de evidencia guías de entrevista, convocatorias a las reuniones de apertura y cierre con borrador de acta, la derivación de las no conformidades a Acciones Correctivas, el resumen ejecutivo para la dirección, la lectura de las respuestas recibidas y la revisión del equipo auditor. Nada se envía sin aprobación; el envío es simulado.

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

## Agente v0.7: pruebas sobre registros

Los registros operativos (consentimientos, EIPD, solicitudes ARCO-P, transferencias y divulgaciones, inventario de activos) se auditan como lo haría un auditor: con consultas a la BD-PIMS-UNSA sobre la población completa y una lista de excepciones (ISO 19011:2026 6.4.7 y Anexo A.6). `agente/registros.py` prepara las pruebas **RG-01 a RG-08 sin IA**; cada lote de SK-02 recibe solo las pruebas de sus requisitos, como bloques `<<<REGISTRO RG-NN>>>` citables igual que un documento (`skill/sk02/criterios.md` §8).

| Prueba | Requisitos | Qué comprueba |
|---|---|---|
| RG-01 | A.1.2.4 · A.1.2.5 | Consentimientos vigentes con evidencia del otorgamiento |
| RG-02 | A.1.3.5 | Retiros con fecha, motivo y evento en el historial |
| RG-03 | A.1.2.6 | EIPD de cada activo: fecha, conclusión, riesgo residual aceptable y revisión no vencida |
| RG-04 | A.1.2.2 · A.1.2.9 | Inventario de activos frente a las filas del RAT de los documentos |
| RG-05 | A.1.4.8 · A.1.4.9 | Plazo de conservación y método de eliminación por activo |
| RG-06 | A.1.5.2 · A.1.5.3 | Base documentada de los flujos y operaciones transfronterizos |
| RG-07 | A.1.5.4 · A.1.5.5 | Transferencias y divulgaciones completas; anulaciones con motivo |
| RG-08 | A.1.3.7 · A.1.3.9 · A.1.3.10 · 9.1 | Plazo de las solicitudes ARCO-P en días hábiles (feriados nacionales, Semana Santa incluida), indicador recalculado y notas de las respuestas de acceso |

El modelo recibe solo códigos, fechas, cargos y conteos: **ningún nombre, correo ni documento de identidad de los titulares**. Corte de los registros: `corte_registros` del plan (por defecto, su fecha de inicio). Por eso las exportaciones de esas tablas (SIM-PIMS-21, 22, 25, 27 y 28) están en `simulacion/registros/` y no en la carpeta de evidencias; SIM-PIMS-23, 24 y 26 siguen como documentos porque la BD no tiene tablas de encargados, avisos ni eliminaciones. Salidas: `pruebas_registros.md/.csv` y una sección del informe. Las ejecuciones anteriores se reprocesan sin este paso.

**v0.7.1 (tras la ejecución 10):**
- **Citas débiles** (`agente/verificar.py`, sin IA): un «Respalda» apoyado en un encabezado de tabla, un título, el propósito del documento, el historial de cambios, el texto de la acción comprometida o un texto de menos de 3 palabras va a la segunda pasada con el motivo. Si sigue débil (salvo el propósito), el resultado queda como máximo en O. Una cita no verificable sigue contando como «Falta».
- **Citas reconocidas:** el verificador acepta la cita con o sin viñetas o números de lista, con la elisión «(...)» y sin la referencia que el modelo a veces repite dentro de las comillas (en la ejecución 12, 65 → 22 citas no literales).
- **Seguimiento coherente** (ISO 19011 6.7): una acción no es EFICAZ si el mismo requisito (cláusulas 4–10) sale N u O en esta auditoría. El historial de cambios no es evidencia de eficacia (`skill/sk02/seguimiento.md`).
- **RG-09** (7.5.2 · 7.5.3): estado de aprobación de cada documento de evidencia, según su encabezado y la lista maestra (`core_document`).
- Pruebas: `pruebas/prueba_verificador.py`.

**v0.7.2 (paso F):** cuando el modelo escribe «|» dentro de una celda, la fila se reconstruye. El resultado es la primera celda válida desde la 4.ª columna, y antes esas filas se perdían. `agente/medir_varias.py` consolida varias ejecuciones con la media y el rango.

## Agente v0.8: formularios del PIMS llenos

Al terminar cada auditoría, el agente llena los formularios que manda el procedimiento FOR-PIMS-10:
- **FOR-PIMS-10-A3**, la lista de verificación: preguntas, aplicabilidad según la declaración, resultado, evidencia y revisión humana;
- **FOR-PIMS-10-A4**, el informe: contenidos a)–k) de ISO 19011 6.5.1, grado de cumplimiento por cláusula, conclusiones y firma del auditor líder;
- **FOR-PIMS-10-A5**, el seguimiento entre auditorías.

Hay dos versiones:
- el **borrador**, con las propuestas del agente, en `formularios_pims/` de la ejecución;
- la **revisada**, que aplica la revisión del equipo registrada en la app.

Se ven y descargan en **Informes y formularios → Formularios del PIMS** (también para las ejecuciones guardadas) o con:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m agente.formularios_pims "resultados_agente\ejecucion19_*" --salida formularios_salida
.\.venv\Scripts\python.exe -X utf8 -m agente.formularios_pims "resultados_agente\<ejecución>" --revisado
```

Los formularios se arman sin IA a partir de los archivos de la ejecución y no cambian el análisis: los resultados son los de la v0.7.2. Los campos de firma y aprobación quedan para el equipo auditor. Pruebas: `pruebas/prueba_formularios.py`.

## Interfaz v0.9: menú lateral y revisión con historial

El diseño visual se adaptó de la propuesta alternativa del equipo (`InformeInformacion/Otra_Alternativa_Agente/`): menú lateral azul marino, tarjetas de indicadores, insignias de estado, línea de etapas y citas (`agente/interfaz.css`, `agente/presentacion.py`). Las pantallas de la alternativa leen sus propios expedientes; aquí se conectaron a `resultados_agente/`. El motor del agente no cambió.

| Sección | Qué hay |
|---|---|
| Inicio | Ejecuciones, evaluaciones de política, hallazgos y pendientes de revisión; actividad reciente; seguimiento de la auditoría anterior |
| Ejecutar auditoría | Plan y evidencias, botón de ejecución y **etapas** de la ejecución seleccionada (evidencias, registros, SK-02, seguimiento 19011 6.7, SK-03, SK-04, verificación, formularios, revisión) con las solicitudes a Gemini |
| Resultados | Lista de verificación filtrable, planes de acción, seguimiento, pruebas sobre registros, cambios entre versiones, programa y precisión |
| Revisión del equipo | Decisión por hallazgo, detalle con la evidencia citada y el requisito, e **historial de decisiones** |
| Informes y formularios | Informe, FOR-PIMS-10-A3/A4/A5 (borrador o revisado), verificación y descargas |
| Evaluar política · Chat · Asistente · Acerca de | Como antes |

La auditoría se elige una sola vez en el menú lateral y vale para todas las secciones. `?seccion=Resultados` en la URL abre una sección directamente.

**Dónde aparece cada evidencia** (`agente/ubicar.py`): en **Revisión del equipo → Detalle por hallazgo**, cada cita se busca sin IA en los documentos y se muestran el documento, la versión, la sección (o la página en un PDF) y el fragmento, con su estado: literal, en otro documento, aproximada, no encontrada, falta declarada o prueba sobre registros (RG-…). En la Ejecución 19: 31 literales, 3 aproximadas, 1 en otro documento, 5 no encontradas, 5 de registros y 1 falta declarada. El Asistente responde además cuántas auditorías hay en la BD y distingue los responsables confirmados (BD) de los propuestos; el Chat indica en qué documento está de verdad una cita mal atribuida. **Preguntas no previstas:** el Asistente recibe además el equipo auditor (cargos), incidentes del año, riesgos del periodo y el motivo de cada seguimiento (anonimizado); el Chat tiene una ficha del agente (N/O/M, medición del paso F, límites) y remite a la sección correcta cuando el dato no está en la ejecución; ante un 429 por minuto Gemini se reintenta y los errores se muestran en español. Preguntas típicas del auditor: `docs/guion_demostracion.md`.

**Revisión con historial** (`agente/revision.py`): reclasificar o descartar exige un motivo; si falta, no se guarda nada. `revision_equipo.csv` guarda la decisión vigente (la usan los formularios revisados) y conserva el revisor y la fecha de las filas que no cambian. `revision_equipo_historial.csv` agrega una fila por cada cambio (anterior → nueva, motivo, revisor y fecha) y nunca se reescribe.

## Agente v0.6: asistente del auditor

Plan y criterios: `docs/plan_asistente_auditor.md`. Trabaja sobre una ejecución v0.5 (con `seguimiento.csv`) y la BD-PIMS-UNSA. Es distinto de `asistente/`, que guarda la identidad del asistente conversacional del paso 3 del curso.

| Pieza | Qué hace | Usa IA |
|---|---|---|
| `agente/asistente_instrucciones.md` | Instrucciones del asistente con los 4 pilares **RAFA** (Rol, Acción, Formato, Ajuste) | — |
| `agente/asistente.py` | Interpreta la instrucción con **function calling** (10 herramientas: `citar_implicados`, `recordar_planes`, `pedir_evidencia`, `preparar_entrevistas`, `consultar`, `convocar_reunion`, `derivar_no_conformidades`, `resumen_direccion`, `revisar_respuestas`, `revisar_equipo_auditor`); si Gemini no responde, con reglas. Prepara el lote de borradores, lo verifica y, tras la aprobación, lo envía | 1 llamada para interpretar + 1 por plantilla |
| `agente/asistente_datos.py` | Destinatarios y grupos **por regla**: N o seguimiento NO EFICAZ → advertencia (y pregunta «¿qué necesita para cumplir?»); O, M o EN PLAZO → atención; EFICAZ → felicitación. Resuelve el cargo registrado (con el nombre de su año) a la persona que lo ocupa hoy; si no puede, pregunta | No |
| `agente/plantillas_correo/` | Una plantilla por caso, cada una con su RAFA y un texto de respaldo. El modelo solo escribe el párrafo central; saludo, indicaciones, lista de hallazgos, firma y aviso de IA los arma el programa | — |
| `conexion/correo.py` | Lista blanca `@unsa-simulada.example`, `.eml`, invitación `.ics`, adjuntos (.csv, .md), entrega opcional a Mailpit y lectura de su bandeja (respuestas) | No |

Reglas: a Gemini solo van cargos, códigos y resúmenes (nunca nombres ni correos); cada persona ve solo sus hallazgos; el párrafo del modelo se descarta si menciona hallazgos ajenos, fechas, nombres, enlaces o sanciones; los correos los firma y aprueba el usuario de la aplicación; todo queda en `resultados_asistente/<lote>/bitacora.json`. Las respuestas de los implicados se registran en `resultados_asistente/necesidades_derivadas.csv` como propuesta de derivación a **Acciones Correctivas** (`core_auditactionplan` es AUD → ACC) o a **Capacitación** (`core_training*`): el Agente de Auditoría no escribe en las tablas de otros agentes.

Bandeja de correo simulada (opcional, con Docker Desktop abierto):

```powershell
docker run -d --name mailpit-pims -p 8025:8025 -p 1025:1025 axllent/mailpit
$env:ASISTENTE_SMTP = "localhost:1025"
```

Los correos aprobados aparecen en `http://localhost:8025`. Sin Mailpit (o en la nube) se guardan como `.eml` y se descargan desde la aplicación.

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

```powershell
.\.venv\Scripts\python.exe -m agente.asistente resultados_agente\ejecucion9_20261202-222400_AUD-2026-001 "Cita a los implicados mañana a las 10:00 en la Oficina de Gestión de la Calidad" --firmante "Su nombre" --cargo-firmante "Auditor interno"
```

(asistente del auditor: prepara los borradores en `resultados_asistente/`; `--seco` sin Gemini; `--aprobar-todo` solo para pruebas.)

```powershell
.\.venv\Scripts\python.exe -X utf8 pruebas\prueba_asistente.py
```

(pruebas del asistente sin red, con respuestas falsas de Gemini.)

```powershell
.\.venv\Scripts\python.exe -X utf8 pruebas\prueba_coherencia_simulacion.py
```

(coherencia de la simulación sin red: documentos SIM-PIMS, BD-PIMS-UNSA y formularios dicen lo mismo, y los vacíos sembrados siguen en su lugar. Correrla después de regenerar los datos.)

```powershell
.\.venv\Scripts\python.exe -X utf8 pruebas\prueba_verificador.py
.\.venv\Scripts\python.exe -X utf8 pruebas\prueba_app.py
.\.venv\Scripts\python.exe -X utf8 pruebas\prueba_formularios.py
```

(La primera prueba las reglas del verificador de citas. La segunda es una prueba de humo de la interfaz con `AppTest`: acceso con contraseña, las nueve secciones del menú con ejecuciones nuevas y antiguas, el botón «Ejecutar auditoría» con el agente simulado y la revisión del equipo con su historial sobre una copia temporal; no llama a Gemini.)

> **Cuota de Gemini:** con 28 documentos y las pruebas sobre registros, cada llamada de SK-02 lleva ~47 000 a 52 000 tokens estimados (unas 17 llamadas con la segunda pasada y el seguimiento; Google cuenta ≈ 1 millón de tokens de entrada por auditoría). `agente/auditar.py` espera lo necesario para no pasar de 150 000 tokens estimados por minuto (el nivel gratuito admite 250 000, pero Google cuenta más tokens que la estimación); una auditoría completa tarda unos minutos más.

## Publicar en la nube

Ver `docs/despliegue_nube.md` (Streamlit Community Cloud, gratuito): repositorio, rama, Python 3.12, secretos y lista de comprobación. La clave y la contraseña de la aplicación se configuran como secretos de la plataforma. La aplicación se probó en un clon limpio con solo `requirements.txt` (2026-12-09).

## Cuota y datos

- Evaluar una política: 1 solicitud · Auditoría completa: de 13 a 16 (9 lotes, seguimiento de hallazgos anteriores, segunda pasada, hallazgos y conclusiones) · Chat: 1 por pregunta · Asistente: de 1 a 5 por pedido (interpretar + un párrafo por grupo).
- En el nivel gratuito, Google puede usar el contenido enviado: envíe solo documentos públicos o de prueba y oculte los nombres de personas.

## Resultados de las pruebas

**Medición final (paso F, agente v0.7.2, 3 ejecuciones reales con `gemini-3.5-flash-lite`):**
- 13.0 de 17 vacíos sembrados detectados (rango 12–14), 11.7 con la clasificación exacta;
- 26 posibles falsos positivos (rango 15–33), revisados a mano;
- 4 de 5 hallazgos anteriores con el seguimiento correcto.

Detalle, revisión de los falsos positivos y limitaciones: [docs/medicion_paso_F.md](docs/medicion_paso_F.md). Lo que sigue es el historial de las primeras versiones.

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
