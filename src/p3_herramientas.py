# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
import re

from langchain_core.tools import tool

import mesa
from motor import buscar_en_mcp, llamar_api


# ══ A) TU HERRAMIENTA PROPIA ═══════════════════════════════════════════════════════════════════════
@tool
def evaluar_pedido(pedido_id: str) -> dict:
    """Evalúa un pedido: revisa si hay existencias del sabor pedido, la zona de entrega del cliente y la prioridad
    (alta si el texto dice urgente o para hoy). Úsala antes de registrar o confirmar un pedido."""
    if not mesa._id_valido(pedido_id):
        return {"error": "pedido_id inválido: debe verse como P-201"}
    t = mesa._ticket(pedido_id.strip().upper())
    if not t:
        return {"error": f"No existe el pedido {pedido_id.strip().upper()}"}
    inv = mesa.INVENTARIO.get(t.get("sabor"))
    if not inv:
        return {"error": f"El sabor del pedido {t['id']} no está en el inventario"}
    texto = (t["asunto"] + " " + t["cuerpo"]).lower()
    urgente = any(p in texto for p in ("urgente", "hoy", "lo antes posible"))
    zona = mesa.CLIENTES.get(t["cliente"], {}).get("zona")
    return {"pedido": t["id"], "estado": t["estado"], "sabor": inv["nombre"], "cantidad": t["cantidad"],
            "porciones_disponibles": inv["porciones_disponibles"],
            "hay_existencias": inv["porciones_disponibles"] >= t["cantidad"],
            "zona": zona, "prioridad": "alta" if urgente else "media"}


# ══ B) SERVICIO EXTERNO 1 · API REST: Open-Meteo (no pide llave) ═══════════════════════════════════
ZONAS = {"centro": ("Centro", 20.5937, -100.3899), "juriquilla": ("Juriquilla", 20.7019, -100.4466)}
CODIGOS_LLUVIA = set(range(51, 68)) | {80, 81, 82} | {95, 96, 99}


@tool
def clima_entrega(zona: str) -> dict:
    """Consulta el clima actual y la probabilidad de lluvia de las próximas 6 horas en una zona de entrega
    (Centro o Juriquilla), con Open-Meteo. Úsala antes de confirmar o agendar una entrega."""
    clave = zona.strip().lower() if isinstance(zona, str) else ""
    if clave not in ZONAS:
        return {"error": f"zona inválida: usa una de {[z[0] for z in ZONAS.values()]}"}
    nombre, lat, lon = ZONAS[clave]
    url = (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
           "&current=temperature_2m,precipitation,weather_code"
           "&hourly=precipitation_probability&forecast_hours=6&timezone=America%2FMexico_City")
    r = llamar_api(url, timeout=10, intentos=3)                      # tiempo límite + reintentos
    if not r["ok"]:
        return {"error": f"Open-Meteo no está disponible ahora ({r['error']}). No inventes el clima."}
    actual = r["datos"].get("current", {})
    probs = [p for p in (r["datos"].get("hourly", {}).get("precipitation_probability") or []) if p is not None]
    llueve = (actual.get("precipitation") or 0) > 0 or actual.get("weather_code") in CODIGOS_LLUVIA
    return {"zona": nombre, "temperatura_c": actual.get("temperature_2m"), "llueve_ahora": llueve,
            "prob_lluvia_max_6h": max(probs) if probs else None, "fuente": "open-meteo.com"}


# ══ C) SERVICIO EXTERNO 2 · servidor MCP EN LÍNEA ══════════════════════════════════════════════════
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain y LangGraph (servidor MCP en línea) y devuelve fragmentos.
    Úsala cuando alguien de soporte pregunte cómo funciona este agente (memoria, pausas, herramientas)."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor de documentación no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# ══ D) REGISTRO ════════════════════════════════════════════════════════════════════════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [evaluar_pedido, clima_entrega, buscar_documentacion]

# Nivel de riesgo: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (pide aprobación humana)
TIER = {**mesa.TIER_MESA, "evaluar_pedido": 1, "clima_entrega": 1, "buscar_documentacion": 1}

TIPO = {**{n: "propia" for n in mesa.TIER_MESA},
        "evaluar_pedido": "propia", "clima_entrega": "API", "buscar_documentacion": "MCP"}

SERVICIOS = [
    {"nombre": "Open-Meteo (API del clima)", "tipo": "API", "url": "https://api.open-meteo.com/v1/forecast",
     "para": "Revisar el clima y la probabilidad de lluvia de la zona antes de confirmar una entrega."},
    {"nombre": "Documentación de LangChain (servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Responder dudas técnicas de soporte sobre cómo funciona el agente."},
]

ENTRADAS_MALAS = {
    "leer_pedido": [{"pedido_id": ""}, {"pedido_id": None}, {"pedido_id": 12345},
                    {"pedido_id": "P-1; DROP TABLE pedidos"}, {"pedido_id": "x" * 5000}],
    "evaluar_pedido": [{"pedido_id": "../../etc/passwd"}, {"pedido_id": "P-999"}],
    "consultar_inventario": [{"sabor": ""}, {"sabor": "pizza"}, {"sabor": None}],
    "consultar_cliente": [{"cliente_id": ""}, {"cliente_id": "C-99"}, {"cliente_id": "../admin"}],
    "registrar_pedido": [{"pedido_id": "P-999"}, {"pedido_id": ""}],
    "agendar_entrega": [{"pedido_id": "P-201", "fecha_hora": "mañana"}, {"pedido_id": "", "fecha_hora": "2026-12-20 19:00"}],
    "enviar_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"},
                      {"destinatario": "a@b.co", "asunto": "", "cuerpo": ""}],
    "clima_entrega": [{"zona": ""}, {"zona": "Narnia"}, {"zona": "x" * 300}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
}
