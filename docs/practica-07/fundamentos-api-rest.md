# Fundamentos de API REST

## ¿Qué es una API?
Una API permite que dos programas se comuniquen entre sí e intercambien información sin necesidad de conocer cómo está construido internamente el otro sistema.

## ¿Cuál es la función de una API?
Permite solicitar información, enviar datos y realizar acciones entre diferentes aplicaciones o sistemas.

## ¿Qué es REST?
REST es una forma de organizar la comunicación entre sistemas utilizando HTTP para consultar, crear, modificar o eliminar información.

## ¿Qué es un recurso?
Un recurso es el elemento que un sistema administra. En nuestro proyecto, los recursos son los dispositivos de red, como routers, switches y computadoras.

## ¿Qué es un endpoint?
Es una dirección específica a la que se envían solicitudes para acceder a un recurso o realizar alguna operación.

Ejemplo:
`/api/dispositivos`

## ¿Qué es HTTP?
HTTP es un protocolo que permite la comunicación entre un cliente y un servidor, mediante solicitudes y respuestas.

## ¿Qué es Request y Response?
- **Request:** es la solicitud que el cliente envía al servidor para pedir información o realizar una acción.
- **Response:** es la respuesta que el servidor devuelve después de procesar la solicitud.

## Métodos HTTP

| Método | Función | Ejemplo en el proyecto |
|---|---|---|
| GET | Consultar información | Consultar dispositivos |
| POST | Crear información nueva | Agregar un dispositivo |
| PUT | Actualizar información | Modificar la IP de R1 |
| DELETE | Eliminar información | Eliminar un dispositivo |

## Códigos de estado HTTP

| Código | Significado |
|---|---|
| 200 | Solicitud realizada correctamente |
| 201 | Registro creado correctamente |
| 400 | Solicitud incorrecta |
| 404 | Recurso no encontrado |
| 500 | Error interno del servidor |