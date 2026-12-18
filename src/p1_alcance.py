# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Reemplaza TODO lo que está entre comillas por TU proyecto (puede ser el de la Unidad 3).
# Escribe tareas VERIFICABLES («agenda la reunión en Calendar»), no vagas («ayuda al equipo»).

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Agente de pedidos de boneless",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "El negocio recibe pedidos de boneless, alitas y papas por formulario y mensajes, y debe revisar inventario por salsa y porción junto con el clima antes de confirmar entregas.",
    "brecha":    "Cada pedido debe ser revisado y registrado a mano así como atendido por lo que cuesta tiempo el validar las existencias de producto, revisar el clima para saber si esta lloviendo, la zona de entrega y hacer el registro del pedido en el calendario.",
    "impacto":   "Los clientes esperan confirmación sin certeza de disponibilidad, se aceptan órdenes sin stock suficiente y se retrasan las entregas cuando hay lluvia.",
    "necesidad": "Un agente que verifique inventario y clima con fuentes reales, registre pedidos internamente y exija aprobación humana antes de confirmar o agendar entregas.",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lee los pedidos y revisa la disponibilidad según sabor, porciones y clima.", False, ""),
        ("Registra internamente el pedido validado y descuenta porciones del inventario.", False, ""),
        ("Envía la confirmación al cliente y agenda el pedido en el calendario.", True,
         "Confirmar pedidos y comprometerse a entregas tienen un efecto directo en el cliente por lo que un error puede generar pedidos duplicados o entregas incumplidas lo cual afecta al cliente y al negocio."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No procesa cobros, reembolsos ni datos bancarios.",
        "No confirma ni envía correos a direcciones que no pertenezcan a clientes registrados.",
        "No inventa existencias ni pronósticos meteorológicos: si Open-Meteo, el servidor MCP, o la herramienta no responden, lo indica.",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Listar y leer pedidos pendientes junto con el inventario por sabor y porción.",
        "Consultar el clima actual o el del horario mediante la API de Open-Meteo antes de estimar entrega.",
        "Consultar documentación técnica de soporte mediante un servidor MCP en línea.",
        "Enviar un correo de confirmación y agendar la entrega solo con aprobación humana.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 s con el modelo gratuito.",
        "Recordar las preferencias del usuario y conservar el historial de la conversación del cliente tras un reinicio mediante SQLite.",
        "Seguridad: ninguna llave en el repositorio y ningún dato personal sin enmascarar en las respuestas.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/Jacec-Martinez/Proyecto-agente-de-pedidos-de-boneless"
