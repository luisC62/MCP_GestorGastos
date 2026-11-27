"""Prueba rápida del servidor MCP del gestor de gastos.

Necesita la API y el servidor MCP arrancados. Borra solo el gasto que crea.
"""

import asyncio
import re
import sys
from datetime import date

from fastmcp import Client

URL_MCP = "http://127.0.0.1:8001/mcp"

# En Windows la consola usa cp1252 por defecto y no muestra bien los euros.
sys.stdout.reconfigure(encoding="utf-8")


def _texto(resultado):
    """Saca el texto de la respuesta de una herramienta."""
    return "\n".join(
        parte.text for parte in resultado.content if hasattr(parte, "text")
    )


async def main():
    hoy = date.today()

    async with Client(URL_MCP) as cliente:
        herramientas = await cliente.list_tools()
        print("Herramientas disponibles:")
        for herramienta in herramientas:
            print(f"- {herramienta.name}")

        creado = await cliente.call_tool(
            "crear_gasto",
            {
                "cantidad": 3.5,
                "tipo": "prueba",
                "descripcion": "Gasto de prueba MCP",
                "fecha": hoy.isoformat(),
            },
        )
        texto_creado = _texto(creado)
        print(f"\n{texto_creado}")

        # El id viaja dentro del texto que devuelve crear_gasto.
        id_creado = int(re.search(r"id (\d+)", texto_creado).group(1))

        for nombre in ("listar_gastos", "total_semanal", "total_mensual"):
            respuesta = await cliente.call_tool(nombre, {})
            print(f"\n{_texto(respuesta)}")

        respuesta = await cliente.call_tool(
            "total_periodo",
            {"inicio": hoy.replace(day=1).isoformat(), "fin": hoy.isoformat()},
        )
        print(f"\n{_texto(respuesta)}")

        respuesta = await cliente.call_tool("borrar_gasto", {"id": id_creado})
        print(f"\n{_texto(respuesta)}")


if __name__ == "__main__":
    asyncio.run(main())
