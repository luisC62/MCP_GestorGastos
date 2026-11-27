## Rol
Actúa como desarrollador experto en Model Context Protocol que escribe código simple, claro y fácil de entender para alguien que está empezando a programar.

## Contexto
Quiero crear desde cero un Servidor MCP, un servicio api para registrar mis gastos personales. Esta es la primera versión y tiene que ser muy simple. 

## Tarea
El Lenguaje utilizado par el será Python. El servidor se comunicará con una API que está funcionando en `http:\\localhost:8000`. La documentación de esta API la puedes encontrar en la dirección `http:\\localhost:8000/docs`. También puedes consultar el fichero `getorGatosAPI.md` para tener más información.
Para programar el servidor MCP utiliza el módulo FastMCP.
Para el transporte de datos se utilizará Streamable HTTP.

Las capacidades del MCP serán:
1. Creación de un gasto
2. Borrado de un gasto.
3. Listado de todos los gastos.
4. Borrado de todos los gastos.
5. Cálculo del total semanal y total mensual gastado.
6. Cálculo del total gastado en un determinado periodo.

## Restricciones y reglas

- Textos de la interfaz en español.
- Código simple, nombres descriptivos y comentarios solo donde aporten.
- La moneda para los gastos será siempre euros.
- Para las fechas, el servidor MCP utiliza librería `datetime`.
- 🚫 Nunca: añadir dependencias, frameworks que no sean FastMCP, o un paso de build.

## Formato de salida
1. Crea los archivos necesarios directamente en la carpeta del proyecto.
3. También crea un README.md para explicar qué es y cómo funciona el nuevo servidor MCP.
2. Al terminar, responde con:
- Un resumen de 3-4 líneas de lo que has creado.
- Los pasos para probarlo.
- Cualquier decisión que hayas tomado por tu cuenta y que yo deba revisar.
- Un ejemplo de utilización de la aplicación.