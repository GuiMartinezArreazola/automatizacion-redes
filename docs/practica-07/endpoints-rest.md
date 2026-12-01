# Diseño de endpoints REST

## 1. Consultar todos los dispositivos

**Método:** GET

**Endpoint:** `/api/dispositivos`

**Información que recibe:** No necesita información adicional.

**Operación:** Consultar y mostrar la lista de todos los dispositivos registrados.

**Respuesta esperada:** Una lista de dispositivos con su ID, nombre, tipo, IP y estado.

**Código HTTP esperado:** 200 OK, si la consulta se realiza correctamente.
## 2. Consultar un dispositivo por ID

**Método:** GET

**Endpoint:** `/api/dispositivos/1`

**Información que recibe:** El ID del dispositivo que se desea consultar.

**Operación:** Buscar un dispositivo específico utilizando su ID.

**Respuesta esperada:** Mostrar la información del dispositivo encontrado o indicar que no existe.

**Código HTTP esperado:** 200 OK si se encuentra el dispositivo y 404 Not Found si no existe.
## 3. Registrar un nuevo dispositivo

**Método:** POST

**Endpoint:** `/api/dispositivos`

**Información que recibe:** Los datos del nuevo dispositivo, como ID, nombre, tipo, IP y estado.

**Operación:** Agregar un nuevo dispositivo al registro de dispositivos.

**Respuesta esperada:** Confirmar que el dispositivo fue registrado correctamente.

**Código HTTP esperado:** 201 Created si el dispositivo se registra correctamente.
## 4. Actualizar un dispositivo

**Método:** PUT

**Endpoint:** `/api/dispositivos/1`

**Información que recibe:** El ID del dispositivo y los nuevos datos que se desean modificar.

**Operación:** Buscar un dispositivo y actualizar su información, como nombre, tipo, IP o estado.

**Respuesta esperada:** Confirmar que los datos del dispositivo fueron actualizados correctamente.

**Código HTTP esperado:** 200 OK si la actualización se realizó correctamente o 404 Not Found si el dispositivo no existe.
## 5. Eliminar un dispositivo

**Método:** DELETE

**Endpoint:** `/api/dispositivos/1`

**Información que recibe:** El ID del dispositivo que se desea eliminar.

**Operación:** Buscar el dispositivo y eliminarlo del registro.

**Respuesta esperada:** Confirmar que el dispositivo fue eliminado correctamente.

**Código HTTP esperado:** 200 OK si se eliminó correctamente o 404 Not Found si el dispositivo no existe.