# Gestión de datos, API REST y pruebas unitarias

## Objetivo

Organizar la información de los dispositivos de red utilizando archivos estructurados, desarrollar funciones en Python para consultar y validar los datos, realizar pruebas unitarias y conocer el funcionamiento de las API REST.
## Datos utilizados

Se trabajó con información de los dispositivos de red identificados en la topología de GNS3. Se registraron datos como el ID, nombre, tipo de dispositivo, dirección IP y estado, para poder organizarlos y consultarlos desde Python.
## Formatos de datos

Durante la práctica se utilizaron tres formatos para representar la información de un dispositivo de red:

- **JSON:** Permite almacenar información de manera organizada y es fácil de utilizar con Python.
- **YAML:** Es un formato sencillo de leer, ya que utiliza una estructura basada en espacios e indentación.
- **XML:** Organiza la información mediante etiquetas, lo que permite identificar cada dato.

Se compararon los tres formatos y se eligió JSON como formato principal para el proyecto, debido a que es fácil de manejar y permite trabajar con la información de manera sencilla.
## Funciones desarrolladas

Se creó el archivo `gestion_datos.py` en Python, donde se desarrollaron tres funciones principales:

- `cargar_dispositivos()`: permite leer y cargar los datos del archivo JSON.
- `buscar_dispositivo()`: permite buscar un dispositivo utilizando su ID.
- `validar_dispositivo()`: comprueba que los datos del dispositivo estén completos y sean válidos.
## Pruebas unitarias

Se realizaron pruebas unitarias utilizando el módulo `unittest` de Python para comprobar que las funciones trabajaran correctamente.

Se realizaron 8 pruebas para verificar la búsqueda de dispositivos, la carga del archivo JSON y la validación de los datos, incluyendo casos con información incompleta, nombre vacío, IP vacía y tipo incorrecto.

Todas las pruebas se ejecutaron correctamente, obteniendo un resultado de `OK`.
## Comandos utilizados

Para ejecutar las pruebas unitarias desde la terminal de VS Code se utilizó el siguiente comando:

```bash
python -m unittest discover -s tests -v

Con esto dejamos registrado el comando que utilizaste para comprobar que las 8 pruebas funcionaran.
## Resultados obtenidos

Las funciones desarrolladas permitieron cargar, buscar y validar información de los dispositivos de red. Se ejecutaron 8 pruebas unitarias y todas fueron aprobadas, comprobando que el programa funcionara correctamente con datos válidos e inválidos.
## Conceptos de API REST

Una API permite que diferentes programas se comuniquen entre sí e intercambien información. REST es una forma de organizar esa comunicación utilizando recursos y métodos HTTP.

En nuestro proyecto, los dispositivos de red serían los recursos que se pueden consultar, registrar, modificar o eliminar.

Los principales métodos HTTP utilizados son:

- **GET:** Consultar información.
- **POST:** Registrar información nueva.
- **PUT:** Actualizar información existente.
- **DELETE:** Eliminar información.
## Endpoints propuestos

| Método HTTP | Endpoint | Función |
|---|---|---|
| GET | /api/dispositivos | Consultar todos los dispositivos |
| GET | /api/dispositivos/1 | Consultar un dispositivo por ID |
| POST | /api/dispositivos | Registrar un nuevo dispositivo |
| PUT | /api/dispositivos/1 | Actualizar un dispositivo |
| DELETE | /api/dispositivos/1 | Eliminar un dispositivo |
## Conclusión

Durante esta práctica aprendimos a organizar la información de los dispositivos de red mediante archivos JSON, YAML y XML. También desarrollamos funciones en Python para cargar, buscar y validar información, y comprobamos su funcionamiento mediante 8 pruebas unitarias.

Además, aprendimos los conceptos básicos de las API REST y cómo se utilizan los métodos HTTP para consultar, registrar, actualizar y eliminar información. Esto nos ayuda a tener una mejor organización y una base para futuros proyectos de automatización de redes.