# API REST con Flask para Gestión de Dispositivos de Red

## 1. Objetivo de la API
Desarrollar una API REST mediante el framework Flask en Python que permita administrar la información de los dispositivos de red del proyecto integrador mediante operaciones CRUD (Crear, Consultar, Actualizar y Eliminar), utilizando el archivo `data/dispositivos.json` como almacenamiento persistente.

## 2. Tecnologías utilizadas
* **Lenguaje:** Python 3.x
* **Framework Web:** Flask
* **Formato de intercambio de datos:** JSON
* **Pruebas:** Módulo `unittest` de Python
* **Control de versiones:** Git y GitHub

## 3. Estructura de archivos
```text
automatizacion-redes/
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── data/
│   └── dispositivos.json
├── tests/
│   └── test_gestion_datos.py
├── docs/
│   ├── practica-07/
│   └── practica-08/
│       └── README.md
└── requirements.txt
```
## 4. Instrucciones para instalar dependencias

1. Clonar el repositorio y ubicarse en la carpeta raíz `automatizacion-redes`.
2. Crear y activar el entorno virtual:
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. Instalar las bibliotecas necesarias desde `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
4. Verificar que Flask quedó instalado correctamente:
   ```bash
   python -c "import flask; print('Flask instalado correctamente')"
   ```

## 5. Instrucciones para ejecutar Flask

Con el entorno virtual activado y desde la raíz del proyecto, ejecutar:

```bash
python src/api/app.py
```

El servidor se iniciará en modo de depuración (`debug=True`) en la dirección local `http://127.0.0.1:5000/`. Para detenerlo, presionar `Ctrl + C` en la terminal.

## 6. Descripción de cada endpoint

| Método HTTP | Endpoint | Operación | Descripción | Códigos de respuesta |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | Estado | Verifica que la API de automatización de redes esté en ejecución. | `200 OK` |
| `GET` | `/api/dispositivos` | Read (Todos) | Devuelve la lista completa de dispositivos almacenados en `data/dispositivos.json`. | `200 OK` |
| `GET` | `/api/dispositivos/<int:id>` | Read (Por ID) | Consulta la información de un dispositivo específico mediante su identificador numérico. | `200 OK`, `404 Not Found` |
| `POST` | `/api/dispositivos` | Create | Registra un nuevo dispositivo validando campos obligatorios y asignando un ID autoincremental. | `201 Created`, `400 Bad Request` |
| `PUT` | `/api/dispositivos/<int:id>` | Update | Actualiza los datos (`nombre`, `tipo`, `ip`, `estado`) de un dispositivo existente. | `200 OK`, `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/api/dispositivos/<int:id>` | Delete | Elimina un dispositivo existente del archivo JSON según su ID. | `200 OK`, `404 Not Found` |

## 7. Explicación de las operaciones CRUD

* **Create (`POST`):** Recibe un objeto JSON en el cuerpo de la solicitud mediante `request.get_json()`, comprueba que existan los campos obligatorios (`nombre`, `tipo`, `ip`, `estado`) sin cadenas vacías, calcula el siguiente `id` disponible y guarda el nuevo registro en `data/dispositivos.json`.
* **Read (`GET`):** Lee el contenido del archivo `data/dispositivos.json` mediante `cargar_dispositivos()` y serializa los datos con `jsonify()`, ya sea para retornar todo el inventario o filtrar un registro específico por su `id`.
* **Update (`PUT`):** Localiza un dispositivo mediante su `id`, valida que el cuerpo JSON recibido incluya todos los campos requeridos con formato válido, reemplaza los valores anteriores y persiste los cambios en disco.
* **Delete (`DELETE`):** Busca el registro que coincida con el `id` indicado en la URL, lo remueve de la lista en memoria y actualiza el archivo `data/dispositivos.json`.

## 8. Ejemplos de solicitudes y respuestas

### 1. Consultar un dispositivo por ID (`GET /api/dispositivos/1`)
**Respuesta (`200 OK`):**
```json
{
    "id": 1,
    "nombre": "R1",
    "tipo": "Router",
    "ip": "192.168.2.1",
    "estado": "Activo"
}
```

### 2. Registrar un nuevo dispositivo (`POST /api/dispositivos`)
**Solicitud (Body JSON):**
```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
}
```
**Respuesta (`201 Created`):**
```json
{
    "mensaje": "Dispositivo registrado correctamente",
    "dispositivo": {
        "id": 6,
        "nombre": "Router-R3",
        "tipo": "Router",
        "ip": "192.168.1.5",
        "estado": "Activo"
    }
}
```

### 3. Actualizar un dispositivo (`PUT /api/dispositivos/6`)
**Solicitud (Body JSON):**
```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Inactivo"
}
```
**Respuesta (`200 OK`):**
```json
{
    "mensaje": "Dispositivo actualizado correctamente",
    "dispositivo": {
        "id": 6,
        "nombre": "Router-R3",
        "tipo": "Router",
        "ip": "192.168.1.5",
        "estado": "Inactivo"
    }
}
```

### 4. Eliminar un dispositivo (`DELETE /api/dispositivos/6`)
**Respuesta (`200 OK`):**
```json
{
    "mensaje": "Dispositivo eliminado correctamente"
}
```

### 5. Consulta de dispositivo inexistente (`GET /api/dispositivos/999`)
**Respuesta (`404 Not Found`):**
```json
{
    "error": "Dispositivo no encontrado"
}
```

## 9. Evidencias de ejecución

* **Arranque del servidor Flask:** Ejecución de `python src/api/app.py` en terminal respondiendo en `http://127.0.0.1:5000/`.
* **Consultas en navegador (`GET`):** Visualización de respuestas JSON en `/` y `/api/dispositivos`.
* **Pruebas CRUD (`POST`, `PUT`, `DELETE`):** Creación, actualización y eliminación de registros verificando la persistencia directa en `data/dispositivos.json`.
* **Pruebas unitarias:** Ejecución exitosa de `python -m unittest discover -s tests -v` comprobando la compatibilidad con las funciones de `src/gestion_datos.py`.

## 10. Conclusiones del equipo

El desarrollo de esta API REST con Flask permitió transformar las funciones locales de gestión de datos en un servicio web estructurado capaz de recibir solicitudes HTTP, validar estructuras JSON y devolver respuestas con códigos de estado estándar (`200`, `201`, `400`, `404`). Mediante el uso de rutas relativas con `pathlib` y operaciones de lectura/escritura sobre `data/dispositivos.json`, se logró mantener la persistencia de la información incluso al reiniciar el servidor, sentando una base escalable para automatizar el inventario y monitoreo de dispositivos de red.
