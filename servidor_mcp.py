"""Servidor MCP del gestor de gastos con transporte Streamable HTTP.

Sus herramientas hablan con la API de gastos que escucha en 127.0.0.1:8000.
"""

import json
from datetime import date, datetime
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from fastmcp import FastMCP

URL_API = "http://127.0.0.1:8000"
PUERTO_MCP = 8001
RUTA_MCP = "/mcp"
FORMATO_FECHA = "%Y-%m-%d"

mcp = FastMCP("Gestor de Gastos")


class ErrorApi(Exception):
    """La API no ha podido atender la petición."""


def _llamar_api(ruta, metodo="GET", cuerpo=None):
    """Envía una petición a la API y devuelve su respuesta JSON."""
    datos = None
    cabeceras = {}
    if cuerpo is not None:
        datos = json.dumps(cuerpo).encode("utf-8")
        cabeceras["Content-Type"] = "application/json"

    peticion = Request(URL_API + ruta, data=datos, headers=cabeceras, method=metodo)
    try:
        with urlopen(peticion, timeout=5) as respuesta:
            return json.loads(respuesta.read().decode("utf-8"))
    except HTTPError as error:
        try:
            detalle = json.loads(error.read().decode("utf-8")).get("detail", error.reason)
        except (ValueError, UnicodeDecodeError):
            detalle = error.reason
        raise ErrorApi(f"La API devolvió un error ({error.code}): {detalle}") from error
    except URLError as error:
        raise ErrorApi(
            f"No se pudo conectar con la API en {URL_API}. "
            "Arráncala con: uv run uvicorn main:app --reload"
        ) from error


def _convertir_fecha(texto):
    """Convierte AAAA-MM-DD a date y avisa si el formato no es correcto."""
    try:
        return datetime.strptime(texto, FORMATO_FECHA).date()
    except (TypeError, ValueError):
        raise ValueError(f"La fecha '{texto}' debe tener el formato AAAA-MM-DD.") from None


@mcp.tool
def crear_gasto(
    cantidad: float, tipo: str, descripcion: str, fecha: str | None = None
) -> str:
    """Registra un gasto en euros. Si se omite la fecha, se usa la de hoy."""
    if fecha is None:
        fecha = date.today().isoformat()
    else:
        fecha = _convertir_fecha(fecha).isoformat()

    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor que 0 euros.")
    if not tipo.strip() or not descripcion.strip():
        raise ValueError("El tipo y la descripción no pueden estar vacíos.")

    gasto = _llamar_api(
        "/gastos",
        "POST",
        {
            "fecha": fecha,
            "cantidad": cantidad,
            "tipo": tipo.strip(),
            "descripcion": descripcion.strip(),
        },
    )
    return (
        f"Gasto creado con id {gasto['id']}: {gasto['fecha']} | "
        f"{gasto['cantidad']:.2f} € | {gasto['tipo']} | {gasto['descripcion']}"
    )


@mcp.tool
def borrar_gasto(id: int) -> str:
    """Borra el gasto que tenga el id indicado."""
    if id < 1:
        raise ValueError("El id debe ser un número positivo.")

    respuesta = _llamar_api(f"/gastos/{id}", "DELETE")
    return respuesta.get("mensaje", f"Gasto con id {id} borrado.")


@mcp.tool
def listar_gastos() -> str:
    """Muestra todos los gastos guardados y el total acumulado en euros."""
    gastos = _llamar_api("/gastos")
    if not gastos:
        return "Todavía no hay gastos guardados."

    lineas = [f"Tienes {len(gastos)} gastos:"]
    for gasto in gastos:
        lineas.append(
            f"- id {gasto['id']} | {gasto['fecha']} | {gasto['cantidad']:.2f} € | "
            f"{gasto['tipo']} | {gasto['descripcion']}"
        )
    total = sum(gasto["cantidad"] for gasto in gastos)
    lineas.append(f"Total: {total:.2f} €")
    return "\n".join(lineas)


@mcp.tool
def borrar_todos_los_gastos(confirmar: bool = False) -> str:
    """Borra todos los gastos. Solo se hace si confirmar es verdadero."""
    if not confirmar:
        return "No se ha borrado nada. Pasa confirmar=True para borrar todos los gastos."

    respuesta = _llamar_api("/gastos", "DELETE")
    return respuesta.get("mensaje", "Se han borrado todos los gastos.")


@mcp.tool
def total_semanal() -> str:
    """Devuelve el total gastado en la semana actual (lunes a domingo)."""
    total = _llamar_api("/gastos/total-semanal")
    return (
        f"Total semanal ({total['inicio']} a {total['fin']}): "
        f"{total['total']:.2f} €"
    )


@mcp.tool
def total_mensual() -> str:
    """Devuelve el total gastado en el mes natural actual."""
    total = _llamar_api("/gastos/total-mensual")
    return (
        f"Total mensual ({total['inicio']} a {total['fin']}): "
        f"{total['total']:.2f} €"
    )


@mcp.tool
def total_periodo(inicio: str, fin: str) -> str:
    """Suma los gastos entre dos fechas, ambas incluidas, en formato AAAA-MM-DD."""
    fecha_inicio = _convertir_fecha(inicio)
    fecha_fin = _convertir_fecha(fin)
    if fecha_inicio > fecha_fin:
        raise ValueError("La fecha de inicio debe ser anterior o igual a la de fin.")

    gastos = _llamar_api("/gastos")
    total = sum(
        gasto["cantidad"]
        for gasto in gastos
        if fecha_inicio <= _convertir_fecha(gasto["fecha"]) <= fecha_fin
    )
    return (
        f"Total del {fecha_inicio.isoformat()} al {fecha_fin.isoformat()}: "
        f"{total:.2f} €"
    )


if __name__ == "__main__":
    print(f"Servidor MCP escuchando en http://127.0.0.1:{PUERTO_MCP}{RUTA_MCP}")
    print(f"Conectando con la API en {URL_API}")
    print("Pulsa Ctrl+C para detenerlo.")
    mcp.run(transport="http", host="127.0.0.1", port=PUERTO_MCP, path=RUTA_MCP)
