# Práctica 11-12: Pruebas, validación y presentación del sistema de automatización

**Asignatura:** Automatización de Infraestructura Digital I  
**Integrantes:** Erik Meléndez Escobedo, Lázaro Ezequiel Escamilla Mendoza, Guillermo Martínez Arreazola  
**Grupo:** 3IRI2V  
**Fecha:** 30 de noviembre de 2026

## Propósito
Integrar y validar el sistema de automatización y gestión de infraestructura de red mediante
pruebas de la API con Postman, manejo de errores y comprobación de las operaciones CRUD
desarrolladas con Flask.

El README general del proyecto está en la [raíz del repositorio](../../README.md).

## Contenido de esta carpeta
| Elemento | Descripción |
|---|---|
| [`evidencias/`](evidencias/) | Capturas P11-12_01 a P11-12_14 |
| [`tabla-pruebas.md`](tabla-pruebas.md) | Tabla de pruebas con resultados obtenidos |
| [`postman/`](postman/) | Colección de Postman con las solicitudes de prueba |

## Endpoints probados
| Método | Endpoint | Código de éxito |
|---|---|---|
| GET | `/api/dispositivos` | 200 |
| GET | `/api/dispositivos/<id>` | 200 |
| POST | `/api/dispositivos` | 201 |
| PUT | `/api/dispositivos/<id>` | 200 |
| DELETE | `/api/dispositivos/<id>` | 200 |

## Errores controlados
| Situación | Código |
|---|---|
| Dispositivo inexistente | 404 |
| Campos obligatorios faltantes | 400 |
| JSON inválido | 400 |
| Método no permitido | 405 |

## Evidencias
| N.º | Archivo | Qué muestra |
|---|---|---|
| 01 | `P11-12_01_repositorio.png` | Estructura del repositorio y estado de Git |
| 02 | `P11-12_02_flask_activo.png` | API Flask en ejecución |
| 03 | `P11-12_03_get_dispositivos.png` | GET de todos los dispositivos |
| 04 | `P11-12_04_get_individual.png` | GET de un dispositivo |
| 05 | `P11-12_05_post_registro.png` | POST: registro de un dispositivo |
| 06 | `P11-12_06_put_actualizacion.png` | PUT: actualización |
| 07 | `P11-12_07_delete_eliminacion.png` | DELETE: eliminación |
| 08 | `P11-12_08_error_404.png` | Error 404 |
| 08b | `P11-12_08b_error_404_put.png` | Error 404 al actualizar un dispositivo inexistente |
| 09 | `P11-12_09_error_400.png` | Error 400 por datos incompletos |
| 10 | `P11-12_10_error_json.png` | Error 400 por JSON inválido |
| 11 | `P11-12_11_error_405.png` | Error 405 por método no permitido |
| 12 | `P11-12_12_pruebas_finales.png` | Tabla de pruebas completa |
| 13 | `P11-12_13_readme.png` | README del proyecto |
| 14 | `P11-12_14_github_commit.png` | Repositorio actualizado en GitHub |

## Conclusión
Se comprobó que la API responde correctamente en las cinco operaciones CRUD y que los errores se
manejan de forma controlada, con respuestas en JSON y el código HTTP adecuado.

Para actualizar y eliminar se usó el dispositivo con ID 7, creado durante la prueba de registro,
para no alterar los datos originales.