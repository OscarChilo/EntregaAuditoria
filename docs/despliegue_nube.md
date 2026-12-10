# Publicar la aplicación en Streamlit Community Cloud

Streamlit Community Cloud es un servicio gratuito y no pide tarjeta. Publica la aplicación desde un repositorio de GitHub. **Un integrante del equipo** inicia sesión y pega la clave en la plataforma. La clave nunca va al repositorio.

| Dato | Valor |
|---|---|
| Repositorio | `OscarChilo/EntregaAuditoria` |
| Rama | `paso-e-agente-v0.5` (o `main`, cuando se fusione) |
| Archivo principal | `app.py` |
| Python | **3.12** (probada; ver §5) |
| Dependencias | `requirements.txt`: streamlit, google-genai y pymupdf, con la versión fijada |
| Secretos | `GEMINI_API_KEY` y `APP_PASSWORD` |

## 1. Antes de empezar

- **Quién publica:** Streamlit exige permisos de **administrador** sobre el repositorio, y el permiso de escritura de un colaborador no basta ([documentación](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/connect-your-github-account)). Hay tres opciones:
  - que publique el dueño (OscarChilo);
  - que el dueño dé el rol **Admin** al integrante que publica, en GitHub → Settings → Collaborators;
  - que ese integrante haga un **fork** en su cuenta y publique desde allí. En ese caso, la app solo se actualiza cuando sincroniza el fork.

  Si el repositorio es privado, Streamlit pide además el permiso `repo` de GitHub. Se puede publicar desde cualquier rama, no hace falta `main`.
- **Contraseña:** defina una contraseña (`APP_PASSWORD`). Sin ella, cualquiera con el enlace podría gastar la cuota de Gemini y enviar documentos al nivel gratuito.
- **Repositorio público o privado:** el repositorio incluye la clave de la simulación (`simulacion/clave/`), con los vacíos sembrados. La app no la lee ni la muestra, pero si el repositorio es público, cualquiera puede verla. No incluye texto ni PDF de las normas ISO: los catálogos son paráfrasis con su referencia.

## 2. Publicar

1. Entre en https://share.streamlit.io e inicie sesión **con la cuenta de GitHub**.
2. Pulse **Create app** → **Deploy a public app from GitHub**. La app queda protegida por la contraseña aunque el enlace sea público.
3. Elija el repositorio `OscarChilo/EntregaAuditoria`, la rama `paso-e-agente-v0.5` y el archivo `app.py`. Si quiere, elija también un subdominio, p. ej., `auditoria-pims-unsa`.
4. En **Advanced settings**:
   - **Python version:** 3.12.
   - **Secrets:** pegue esto con los valores reales:

```toml
GEMINI_API_KEY = "su-clave-de-Gemini"
APP_PASSWORD = "su-contraseña"
```

5. Pulse **Deploy**. La primera instalación tarda unos minutos.

## 3. Comprobar después de publicar

1. El enlace pide la contraseña. Con una contraseña incorrecta aparece «Contraseña incorrecta».
2. No aparece el aviso «No hay clave de Gemini». Si aparece, revise **Settings → Secrets**.
3. En el menú lateral, **Auditoría seleccionada** lista las ejecuciones guardadas. La primera es la **Ejecución 19** (medición del paso F); **Inicio** y **Resultados** muestran sus indicadores.
4. En **Evaluar política**, «Evaluar» con la política de ejemplo hace 1 solicitud y tarda unos 30 s.
5. En **Chat**, una pregunta sobre la ejecución 19 hace 1 solicitud.
6. Para la demostración, una auditoría nueva hace unas 17 solicitudes, usa ≈ 1 millón de tokens y tarda **6–8 minutos**. El agente espera solo para no pasar el límite por minuto. Lance solo **una a la vez**.

## 4. Diferencias con la versión local

- **Asistente del auditor:** en la nube no hay Mailpit. Los correos se generan como `.eml` y se descargan, pero no se entregan a un buzón, y el caso «revisar respuestas» no tiene buzón que leer. Las respuestas se pueden probar en local con Docker (`README.md`, «Agente v0.6»).
- **Los archivos nuevos no son permanentes:** lo que se genera en la nube (ejecuciones, revisiones del equipo, lotes del asistente) se borra cuando la aplicación se reinicia o se actualiza. Use los botones **Descargar** para conservarlo.
- **La aplicación se duerme** tras un tiempo sin uso. Al abrirla de nuevo tarda unos segundos en despertar.
- **Datos:** envíe solo documentos públicos o sintéticos. En el nivel gratuito, Google puede usar el contenido enviado.
- **Actualizar:** cada `git push` a la rama publicada actualiza la app sola. Para cambiar la clave o la contraseña: **Settings → Secrets**.

## 5. Prueba previa realizada (2026-12-09)

Se clonó la rama desde GitHub en una carpeta nueva y se creó un entorno con Python 3.12 instalando solo `requirements.txt`, como en la nube:

- Pruebas sin red: verificador 30, coherencia 892 y asistente 62, sin fallas.
- `streamlit.testing.v1.AppTest`, sin secretos, con contraseña y con un `secrets.toml` como el de la nube: 11 pestañas sin excepciones (interfaz anterior a la v0.9; la v0.9 la cubre `pruebas/prueba_app.py`). El acceso con contraseña funciona.
- Con la clave real, la evaluación de política tardó 26 s y el chat 9 s. Una auditoría completa desde el botón de la app hizo 17 llamadas sin errores: 108 requisitos, 19 N y 14 O, y 11 de 17 vacíos sembrados detectados. Esa cifra está un poco por debajo del rango del paso F (12–14), dentro de la variación del modelo.
- **Fallo encontrado y corregido:** el botón «Ejecutar auditoría» fallaba siempre con «Expanders may not be nested inside other expanders», porque `st.status` estaba dentro del expander del formulario. Ahora se ejecuta fuera de él, y lo comprueba `pruebas/prueba_app.py`.

Ajustes a la app hechos tras esta prueba:
- los secretos se leen con `st.secrets.load_if_toml_exists()`, en lugar de depender de una variable de entorno de la nube;
- la carpeta del proyecto se agrega a `sys.path`;
- las ejecuciones se ordenan por la fecha de su nombre, porque en un clon todas tienen la misma fecha de modificación.

En Windows, el clon necesita `git -c core.longpaths=true clone ...` porque hay rutas largas en `resultados/`. En la nube (Linux) no hace falta.
