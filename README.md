# Agente de pedidos de boneless

## Problema
El negocio recibe pedidos de boneless, alitas y papas por formulario y mensajes, y debe revisar inventario por salsa y porción junto con el clima antes de confirmar entregas. Cada pedido debe ser revisado y registrado a mano así como atendido por lo que cuesta tiempo el validar las existencias de producto, revisar el clima para saber si esta lloviendo, la zona de entrega y hacer el registro del pedido en el calendario.

## Qué hace el agente
- Lee los pedidos y revisa la disponibilidad según sabor, porciones y clima.
- Registra internamente el pedido validado y descuenta porciones del inventario.
- Envía la confirmación al cliente y agenda el pedido en el calendario. **(requiere aprobación humana)**

## Qué NO hace
- No procesa cobros, reembolsos ni datos bancarios.
- No confirma ni envía correos a direcciones que no pertenezcan a clientes registrados.
- No inventa existencias ni pronósticos meteorológicos: si Open-Meteo, el servidor MCP, o la herramienta no responden, lo indica.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Open-Meteo (API del clima) | API | Revisar el clima y la probabilidad de lluvia de la zona antes de confirmar una entrega. |
| Documentación de LangChain (servidor MCP) | MCP | Responder dudas técnicas de soporte sobre cómo funciona el agente. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
