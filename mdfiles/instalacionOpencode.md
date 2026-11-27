## ¿Cómo instalo el servidor mcp en opencode?

Para OpenCode V2, tu servidor es remoto (usa Streamable HTTP), así que se registra por URL, no como proceso local.
1. Deja arrancados los dos servicios
- API: uv run uvicorn main:app --reload (en la carpeta de la API).
- MCP: python servidor_mcp.py (en esta carpeta). Debe responder en http://127.0.0.1:8001/mcp.
2. Añádelo al proyecto
Desde la carpeta 02_MCP_gestorGastos:
opencode mcp add gestor-gastos --url http://127.0.0.1:8001/mcp
opencode mcp list
Debe aparecer ✓ gestor-gastos  connected. Tu servidor no pide autenticación, así que no debería salir needs authentication ni haber que iniciar sesión. Si sale, revisa la URL y usa /mcps para ver el estado.
3. Alternativa: configurarlo a mano
Crea opencode.jsonc en la raíz del proyecto con:
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "gestor-gastos": {
        "type": "remote",
        "url": "http://127.0.0.1:8001/mcp"
      }
    }
  }
}
Si lo quieres disponible en todos tus proyectos, añade --global al comando (o pon el mismo JSON en ~/.config/opencode/opencode.jsonc). Los cambios se recargan solos; /reload fuerza la recarga.
4. Cómo usarlo
OpenCode nombra las herramientas <servidor>_<herramienta>, por ejemplo gestor_gastos_crear_gasto o gestor_gastos_total_semanal. Con Code Mode (el modo por defecto) están agrupadas como tools.gestor_gastos.crear_gasto(...). Si las prefieres como herramientas nativas del modelo, añade "codemode": false dentro del servidor.
Si quieres, ejecuto yo ahora mismo el comando opencode mcp add ... en este proyecto y compruebo el estado con opencode mcp list.