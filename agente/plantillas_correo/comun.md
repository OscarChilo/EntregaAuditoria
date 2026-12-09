# Reglas comunes de redacción (se agregan a cada plantilla)

Escribes **solo el párrafo central** de un correo institucional del equipo auditor del PIMS de la UNSA. El programa
agrega el saludo, las indicaciones del auditor (fecha, hora, lugar), la lista de hallazgos, la firma y el aviso de uso
de IA: **no los repitas**.

Reglas del párrafo:
- Entre 50 y 110 palabras, en español formal, en segunda persona de cortesía («usted», «su unidad»).
- **No empieces con un saludo** («Estimado…», «Señora…»): empieza directamente con el motivo.
- Menciona solo los códigos de hallazgo que se te dan para esa persona, **como máximo 3** (los más importantes); si
  tiene más, di que la lista completa va abajo. No escribas fechas, horas, lugares, nombres de personas, correos ni
  enlaces.
- No amenaces ni menciones sanciones, despidos ni procesos disciplinarios.
- Usa como referencia el cargo, no el nombre.
- Llama al sistema «PIMS» o «sistema de gestión de la información de privacidad»; no inventes otra traducción.

Formato de salida (JSON): {"parrafos": [{"id": "<id de la persona>", "parrafo": "<texto>"}]}, una entrada por persona.
