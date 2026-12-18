| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_pedidos_abiertos | propia | 1 | — | Lista los pedidos abiertos (id, asunto y cliente). Úsala para saber qu |
| leer_pedido | propia | 1 | pedido_id | Lee un pedido completo por su id (por ejemplo P-201): sabor, cantidad, |
| consultar_inventario | propia | 1 | sabor | Consulta las porciones disponibles y el precio de un sabor: bbq, bufal |
| consultar_cliente | propia | 1 | cliente_id | Consulta la ficha de un cliente por su id (por ejemplo C-01): nombre,  |
| registrar_pedido | propia | 2 | pedido_id | Registra internamente un pedido abierto y descuenta sus porciones del  |
| agendar_entrega | propia | 3 | pedido_id, fecha_hora | Agenda en el calendario (simulado) la entrega de un pedido ya registra |
| enviar_correo | propia | 3 | destinatario, asunto, cuerpo | Envía un correo de confirmación al cliente (simulado: solo se anota en |
| evaluar_pedido | propia | 1 | pedido_id | Evalúa un pedido: revisa si hay existencias del sabor pedido, la zona  |
| clima_entrega | API | 1 | zona | Consulta el clima actual y la probabilidad de lluvia de las próximas 6 |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial de LangChain y LangGraph (servidor M |