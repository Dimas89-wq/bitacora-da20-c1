# Bitácora digital de mantenimiento del Diamond DA20-C1

**Asignatura:** Lógica de Programación  
**Integrante:** Dimas Daniel Yunda Burgos
**Fecha:** 9 de diciembre de 2026

## Objetivo

Desarrollar un programa de consola en Python para registrar los cambios de aceite y filtro y las revisiones de neumáticos de una aeronave Diamond DA20-C1.El prototipo utiliza datos simulados

## Funcionalidades implementadas

- Registrar la fecha y las horas acumuladas de la aeronave en cada cambio de aceite y filtro.
- Registrar la posición del neumático revisado, la observación y su estado: pendiente o atendida.
- Consultar en el mismo menú el historial de cambios de aceite y las revisiones de neumáticos.
- Validar que las horas sean números enteros no negativos y que las opciones de rueda y seguimiento sean válidas.

## Cómo ejecutar el programa

Con Python 3 instalado, abre una terminal en la carpeta del proyecto y ejecuta `python Bitacora.py`.
Para salir, elige la opción `0`.

## Alcance del prototipo

El programa utiliza datos simulados. Los registros se conservan en memoria
durante la ejecución y se pierden al cerrar el programa.
## Avance de la semana 3

Se diseñó el diagrama de arquitectura y se probó el menú en RAPTOR. Las cinco pruebas cubrieron las opciones de aceite, neumáticos y consulta, el ingreso de una opción inválida y la salida del programa. Después de probar el menú en RAPTOR, se implementó y probó la versión de consola en Python
