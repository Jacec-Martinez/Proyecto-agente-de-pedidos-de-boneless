| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Necesito pausa humana y control de las aristas. |
| Memoria de corto plazo | Checkpointer SQLite con thread_id | Reenviar el historial a mano | Se guarda solo y sobrevive a un reinicio. |
| Memoria de largo plazo | Store por usuario | Un archivo JSON suelto | Se consulta por namespace y es parte del mismo ciclo. |
| Modelo | Gemini (nivel gratuito) | Un modelo de pago | Costo cero; los datos son sintéticos. |
| Clima | API de Open-Meteo con zonas fijas | Pedirle la zona libre al modelo | Apoyate llamando la herramienta clima_entrega para validar el clima de ubicaciones aun cuando estas parescan falsas o inventadas |
| Calendario y correo | Simulados en mesa.py | Conectar Google Calendar y Gmail | Menos permisos que cuidar; el nivel 3 se prueba igual. |