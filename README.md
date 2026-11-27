# Servidor MCP del gestor de gastos

Es un servidor MCP pequeño que permite registrar y consultar gastos personales en euros desde un asistente de IA. No guarda datos por su cuenta: todas las operaciones las hace contra la API del proyecto Gestor de Gastos, que escucha en `http://127.0.0.1:8000`.

Está escrito en Python con **FastMCP** y usa el transporte **Streamable HTTP**. La única dependencia que hay que instalar es `fastmcp`; no hay paso de build ni otros frameworks.

## Archivos

| Archivo | Qué contiene |
|---------|--------------|
| `servidor_mcp.py` | El servidor MCP y sus siete herramientas. |
| `probar_servidor.py` | Cliente de prueba que llama a las herramientas. |
| `gestorGastosAPI.md` | Documentación de la API a la que se conecta. |
| `obsolete/` | Versión antigua del servidor, sin usar. |

## Preparación

Necesitas Python 3.10 o superior y la API del gestor de gastos arrancada. En la carpeta de la API:

```powershell
uv sync
uv run uvicorn main:app --reload
```

Comprueba que responde en <http://127.0.0.1:8000/docs>. Después, en esta carpeta, instala la única dependencia. Si usas el entorno `uv` del proyecto:

```powershell
uv sync
```

O, si prefieres instalarla con pip en tu Python:

```powershell
pip install fastmcp
```

## Arranque

Con `uv`:

```powershell
uv run python servidor_mcp.py
```

Con pip:

```powershell
python servidor_mcp.py
```

El servidor MCP queda disponible en <http://127.0.0.1:8001/mcp>. Se usa el puerto 8001 porque la API ya ocupa el 8000. Para detenerlo, pulsa `Ctrl+C`.

## Herramientas disponibles

Todos los importes son euros y las fechas usan el formato `AAAA-MM-DD`.

| Herramienta | Parámetros | Qué hace |
|-------------|------------|----------|
| `crear_gasto` | `cantidad`, `tipo`, `descripcion`, `fecha` (opcional) | Registra un gasto. Si no se da la fecha, usa la de hoy. Devuelve el id asignado. |
| `borrar_gasto` | `id` | Borra el gasto con ese id. |
| `listar_gastos` | ninguno | Muestra todos los gastos y el total acumulado. |
| `borrar_todos_los_gastos` | `confirmar` (opcional) | Borra todos los gastos solo si `confirmar=True`. No se puede deshacer. |
| `total_semanal` | ninguno | Total de la semana actual, de lunes a domingo. |
| `total_mensual` | ninguno | Total del mes natural actual. |
| `total_periodo` | `inicio`, `fin` | Total entre dos fechas, ambas incluidas. |

Si la API no está arrancada o devuelve un error, la herramienta responde con un mensaje en español explicando qué ha pasado.

## Prueba rápida

Con la API y el servidor MCP arrancados, ejecuta en esta carpeta:

```powershell
uv run python probar_servidor.py
```

(o `python probar_servidor.py` si has instalado con pip)

El script lista las herramientas, crea un gasto de 3,50 € con la fecha de hoy, muestra la lista y los totales, y por último borra **solo** el gasto que ha creado. No llama a `borrar_todos_los_gastos` para no afectar a tus datos.

## Conexión desde un cliente MCP

Un cliente que acepte servidores remotos se configura con la URL del servidor, por ejemplo:

```json
{
  "mcpServers": {
    "gestor-gastos": {
      "url": "http://127.0.0.1:8001/mcp"
    }
  }
}
```

## Ejemplo de utilización

- «Apunta un gasto de 12,50 € en comida del 10 de noviembre con la descripción "menú del día".»
- «¿Cuánto he gastado esta semana?»
- «Dime el total del 1 al 15 de noviembre.»
- «Borra el gasto con id 7.»
- «Borra todos los gastos» → el servidor responde que no ha borrado nada y pide `confirmar=True`.
