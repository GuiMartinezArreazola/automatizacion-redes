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
