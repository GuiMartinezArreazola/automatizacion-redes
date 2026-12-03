# automatizacion-redes
# Mi estación de automatización de redes

## 1. Datos del equipo
## Integrantes:
Erik Meléndez Escobedo
Lázaro Ezequiel Escamilla Mendoza
Guillermo Martínez Arreazola
## Grupo:
3IRI2V
## Asignatura:
Automatización de Infraestructura Digital I
## Fecha: 
7 de Septiembre de 2026

---

## 2. Propósito de la práctica
Instalar y configurar diversas herramientas esenciales para preparar un entorno de desarrollo de software colaborativo y un laboratorio de redes virtuales para la automatización de redes, así como documentar todo el proceso de instalación y verificación

---

## 3. Herramientas instaladas
Durante la práctica se instalaron y verificaron las siguientes herramientas.
1. Python 3: Lenguaje de programación base para el desarrollo de scripts de automatización.
2. Visual Studio Code: Editor de código fuente integrado.
3. Git: Sistema de control de versiones distribuido.
4. Postman: Plataforma y cliente para desarrollo y pruebas de APIs.
5. OpenConnect: Cliente VPN para conexiones remotas.
6. Docker:*Plataforma de virtualización a nivel de sistema operativo para desplegar contenedores.
7. VMware Workstation Pro: Hipervisor de tipo 2 para ejecutar máquinas virtuales.
8. GNS3 GUI y GNS3 VM: Simulador gráfico de redes y su entorno virtual basado en Ubuntu.

---

## 4. Configuración realizada
Identidad de Git: Configuración global del nombre de usuario y correo electrónico asociado a GitHub.
Entorno Virtual en Python: Creación y activación de un entorno aislado dentro de la carpeta del proyecto 
Integración VS Code y Python: Instalación de la extensión oficial de Python y selección del intérprete/entorno virtual activo dentro del editor.
Integración GNS3 GUI y GNS3 VM: Importación de la plantilla en VMware Workstation y posterior habilitación y vinculación desde la interfaz gráfica de GNS3 

---

## 5. Verificación del entorno
Comprobación de versión de Python desde la terminal/Git Bash.
Ejecución correcta del primer script de prueba desde el entorno virtual en VS Code.
Verificación del servicio de Docker mediante la consulta de versión y ejecución de contenedores de prueba.
Verificación del encendido y comunicación adecuada entre GNS3 GUI y la VM en VMware Workstation.

---

## 6. Estructura del proyecto
La estructura de archivos y carpetas del repositorio local y remoto queda organizada de la siguiente manera:
```
automatizacion-redes/
│
├── README.md
│
├── requirements.txt
│
├── src/
│   └── hola_mundo.py
│
├── tests/
│
├── data/
│
└── docs/
    │
    └── practica-01/
        │
        ├── evidencias/
        │   ├── 01-python.png
        │   ├── 02-vscode.png
        │   ├── 03-python-vscode.png
        │   ├── 04-entorno-virtual.png
        │   ├── 05-hola-mundo.png
        │   ├── 06-git.png
        │   ├── 07-git-identidad.png
        │   ├── 08-github.png
        │   ├── 09-postman.png
        │   ├── 10-openconnect.png
        │   ├── 11-docker.png
        │   ├── 12-gns3.png
        │   ├── 13-gns3-vm.png
        │   ├── 14-vmware.png
        │   ├── 15-importacion-gns3-vm.png
        │   └── 16-integracion-gns3.png
        │
        ├── instalacion.md
        ├── configuracion.md
        └── verificacion.md
```

## 7. Problemas encontrados y soluciones
Por el momento no se presentaron problemas.

---

## 8. Conclusiones
La preparación previa de la estación de trabajo es un paso fundamental antes de abordar proyectos de automatización de redes. Herramientas como Python y VS Code nos brindan el entorno de codificación y depuración necesario; Git y GitHub aseguran un control de versiones colaborativo y trazabilidad; Docker y Postman facilitan las pruebas de servicios y APIs de red; mientras que GNS3 y VMware nos otorgan un laboratorio virtual robusto e integrador. Contar con un entorno estandarizado, virtualizado y aislado garantiza un desarrollo ágil, libre de conflictos de dependencias y fácil de replicar.


---

## 9. Práctica 2: Construcción de la red simulada en GNS3

### 9.1 Propósito de la práctica

Construir y configurar una infraestructura de red virtual utilizando GNS3, con el propósito de contar con un entorno de pruebas que posteriormente pueda ser utilizado para desarrollar y comprobar scripts de automatización de redes.

### 9.2 Actividades a realizar

Durante la práctica se trabajará con diferentes dispositivos y topologías de red dentro de GNS3.

1. Construcción de una topología básica utilizando dos PCs y un switch.
2. Configuración de direcciones IP en los dispositivos.
3. Realización de pruebas de conectividad mediante comandos de ping.
4. Construcción de una segunda topología utilizando dos routers y un switch.
5. Configuración de interfaces y direcciones IP en los routers.
6. Configuración de una interfaz Loopback en cada router.
7. Configuración de la dirección IP del switch.
8. Configuración del protocolo OSPF para permitir el intercambio de rutas entre los routers.
9. Verificación de los vecinos OSPF y de las tablas de enrutamiento.
10. Registro de las configuraciones, pruebas y resultados obtenidos durante la práctica.

### 9.3 Infraestructura a utilizar

La práctica utilizará GNS3 como entorno principal para crear una red virtual. Se trabajará con PCs, switches y routers virtuales, realizando las configuraciones necesarias para establecer comunicación entre los diferentes dispositivos.

### 9.4 Integración con el proyecto de automatización

La infraestructura creada servirá como laboratorio para las siguientes prácticas del proyecto. A partir de esta red será posible desarrollar y probar scripts de Python que permitan consultar información de los dispositivos y automatizar diferentes tareas de configuración.

### 9.5 Resultado esperado

Al finalizar la práctica se espera contar con una red virtual funcional, con conectividad entre los dispositivos y con OSPF configurado y verificado. Esta infraestructura quedará disponible como base para continuar con el desarrollo de las prácticas de automatización de redes.

# Práctica 3: Primer programa de Python para representar información de dispositivos

## 1. Propósito

El propósito de esta práctica es desarrollar un programa en Python que permita representar, organizar y mostrar información de dispositivos de red, como routers y switches. Se utilizaron variables, diccionarios, listas, ciclos, condiciones y funciones.

## 2. Conceptos utilizados

- **Variables:** almacenan información de los dispositivos, como el nombre, tipo, dirección IP e interfaz.
- **Tipos de datos:** se utilizaron cadenas de texto (`str`) para representar la información.
- **print():** permite mostrar la información en pantalla.
- **Diccionarios:** agrupan los datos de cada dispositivo mediante claves y valores.
- **Listas:** permiten almacenar varios dispositivos en una misma estructura.
- **Ciclo for:** recorre la lista para mostrar la información de cada dispositivo.
- **Condicional if:** identifica si un dispositivo está activo o requiere atención.
- **Funciones:** permiten reutilizar el código para mostrar la información de los dispositivos.

## 3. Dispositivos representados

| Dispositivo | Tipo   | Dirección IP | Estado | Función      |
| R1          | Router | 10.1.1.1     | Activo | Enrutamiento |
| R2          | Router | 10.1.1.2     | Activo | Enrutamiento |
| S1          | Switch | 10.1.1.3     | Activo | Conectividad |

Nota: las direcciones IP son ejemplos utilizados en el programa y deben verificarse con los datos de la topología de la Práctica 2.

## 4. Evidencias

Las capturas de pantalla de la práctica se organizarán en la carpeta `evidencias`:

- Evidencia 1: estructura del repositorio.
- Evidencia 2: código desarrollado.
- Evidencia 3: ejecución correcta del programa.
- Evidencia 4: representación de R1 y R2.
- Evidencia 5: código con la lista de dispositivos.
- Evidencia 6: ejecución mostrando los dispositivos.
- Evidencia 7: repositorio actualizado en GitHub.

## 5. Problemas y soluciones

| Problema | Causa | Solución |
|---|---|---|
| Git no reconocía la identidad del autor. | No se habían configurado el nombre y el correo. | Se configuraron con `git config --global user.name` y `git config --global user.email`. |
| Conflicto al combinar los historiales de Git. | Los dos historiales tenían versiones diferentes de `hola_mundo.py`. | Se conservó una sola instrucción `print()` y se completó la combinación. |

## 6. Conclusión

Durante esta práctica aprendí a utilizar variables, diccionarios, listas, ciclos, condiciones y funciones en Python. También aprendí a organizar y mostrar información de dispositivos de red mediante un programa. Una de las dificultades fue integrar los cambios del proyecto en Git, pero se resolvió configurando Git y solucionando el conflicto del archivo. Este programa permite organizar información de routers y switches de manera sencilla. En futuras prácticas, estos conocimientos podrán servir como base para consultar información directamente de los dispositivos y desarrollar herramientas de automatización de redes.


## Práctica 3

### Primer programa de Python para representar información de dispositivos

**Estado:** Completada.

Se desarrolló un programa en Python capaz de representar y mostrar información básica de los dispositivos de la infraestructura de red simulada.

**Próximo paso:**

Desarrollar programas que permitan procesar y automatizar información relacionada con la infraestructura de red.

---

### Práctica 4. Exploración de comunidades, documentación y recursos de colaboración

**Estado:** En proceso de documentación y actualización del repositorio.

Se investigaron recursos de documentación técnica y comunidades de colaboración relacionados con Python, GNS3 y Git, con el propósito de encontrar información útil para el desarrollo del proyecto integrador.

**Actividades realizadas:**

- Consulta de documentación técnica de Python, GNS3 y Git.
- Identificación de recursos para resolver dudas relacionadas con programación y redes.
- Investigación de comunidades de colaboración, como Stack Overflow en español, GitHub y la comunidad de GNS3.
- Evaluación de la confiabilidad de tres recursos técnicos.
- Elaboración de una estrategia de investigación para un problema hipotético de búsqueda de dispositivos por nombre en `dispositivos.py`.
- Organización de la documentación, las conclusiones y las evidencias de la práctica.

**Documentación de la práctica:**

Los archivos y las evidencias se organizan en `docs/practica-04/`. La carpeta contiene el README de la práctica, los recursos de Python y redes, la documentación de comunidades de colaboración y las evidencias correspondientes.

Consulta el desarrollo completo en [`docs/practica-04/README.md`](docs/practica-04/README.md).

**Aprendizajes:**

Esta práctica permitió reconocer la importancia de consultar fuentes confiables, comprobar las soluciones antes de aplicarlas y documentar los hallazgos para facilitar el trabajo colaborativo en las siguientes etapas del proyecto.

El problema de búsqueda de dispositivos se utilizó como un caso hipotético para proponer una estrategia de investigación; no implica que el programa haya sido modificado ni que se haya comprobado una solución.



---

# Práctica 11-12: Pruebas, validación y presentación del sistema de automatización

**Integrantes:** Erik Meléndez Escobedo, Lázaro Ezequiel Escamilla Mendoza, Guillermo Martínez Arreazola  
**Grupo:** 3IRI2V  
**Estado:** Completada. Cierre del proyecto integrador.

## Nombre del sistema
Sistema de Automatización y Gestión de Infraestructura de Red.

## Problema que busca resolver
Administrar manualmente los dispositivos de una red es lento y propenso a errores. El sistema
automatiza tareas sobre una red simulada en GNS3 mediante scripts de Python y centraliza la
información de los dispositivos en una API REST.

## Objetivo general
Integrar las topologías de red simuladas, los scripts de automatización y una API REST con Flask
para gestionar la información de los dispositivos, validando su funcionamiento con Postman y el
manejo de errores.

## Arquitectura y componentes
| Componente | Descripción | Ubicación |
|---|---|---|
| Infraestructura simulada | Topologías de red construidas en GNS3 | `docs/practica-02/` |
| Scripts de automatización | Scripts de Python para routers por Telnet | `src/` y `docs/practica-06/` |
| Gestión de datos | Lectura y escritura de dispositivos en JSON | `data/dispositivos.json`, `src/gestion_datos.py` |
| API REST | Aplicación Flask con operaciones CRUD | `src/api/app.py` |
| Pruebas | Pruebas unitarias y pruebas de la API con Postman | `tests/`, `docs/practica-11-12/` |

## Herramientas utilizadas
Python 3.11, Flask, GNS3 con VMware, Postman, Git y GitHub, Visual Studio Code.

## Instalación y ejecución
1. Clonar el repositorio:
   ```powershell
   git clone https://github.com/GuiMartinezArreazola/automatizacion-redes.git
   cd automatizacion-redes
   ```
2. Crear y activar el entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   Si PowerShell bloquea la ejecución de scripts:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```
3. Instalar las dependencias:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Ejecutar la API:
   ```powershell
   python src/api/app.py
   ```
   El servidor queda disponible en `http://127.0.0.1:5000`.

## Descripción de los scripts
| Script | Función |
|---|---|
| `src/api/app.py` | API REST con Flask: operaciones CRUD y manejo de errores |
| `src/dispositivos.py` | Representa dispositivos de red (routers y switches) con diccionarios, listas y funciones |
| `src/gestion_datos.py` | Lee y guarda la información de los dispositivos en formato JSON |
| `src/automatizacion_telnet.py` | Automatiza tareas en los routers por Telnet |
| `src/hola_mundo.py` | Script de prueba del entorno de Python |
| `tests/test_gestion_datos.py` | Pruebas unitarias de la gestión de datos |

## Endpoints de la API
Dirección base: `http://127.0.0.1:5000`

| Método | Endpoint | Descripción | Código de éxito |
|---|---|---|---|
| GET | `/api/dispositivos` | Consulta todos los dispositivos | 200 |
| GET | `/api/dispositivos/<id>` | Consulta un dispositivo | 200 |
| POST | `/api/dispositivos` | Registra un dispositivo | 201 |
| PUT | `/api/dispositivos/<id>` | Actualiza un dispositivo | 200 |
| DELETE | `/api/dispositivos/<id>` | Elimina un dispositivo | 200 |

Ejemplo de cuerpo para POST y PUT:
```json
{
    "nombre": "Switch2",
    "tipo": "Switch Ethernet",
    "ip": "192.168.2.10",
    "estado": "Activo"
}
```

### Manejo de errores
| Situación | Código | Mensaje |
|---|---|---|
| Dispositivo inexistente (GET, PUT, DELETE) | 404 | Dispositivo no encontrado |
| Campos obligatorios faltantes | 400 | Los campos nombre, tipo e ip son obligatorios |
| JSON inválido | 400 | El formato de los datos es incorrecto |
| Método no permitido | 405 | El método HTTP no está permitido en este endpoint |

## Pruebas realizadas
Las pruebas se hicieron con Postman. Las evidencias están en
[`docs/practica-11-12/evidencias/`](docs/practica-11-12/evidencias/)

| No. | Prueba | Esperado | Obtenido | Clasificación |
|---|---|---|---|---|
| 1 | Consultar dispositivos | 200 OK | 200 OK | Exitosa |
| 2 | Consultar dispositivo existente | 200 OK | 200 OK | Exitosa |
| 3 | Registrar dispositivo | 201 Created | 201 Created | Exitosa |
| 4 | Actualizar dispositivo | 200 OK | 200 OK | Exitosa |
| 5 | Eliminar dispositivo | 200 OK o 204 | 200 OK | Exitosa |
| 6 | Consultar dispositivo inexistente | 404 | 404 | Exitosa |
| 7 | Registrar información incompleta | 400 | 400 | Exitosa |
| 8 | Enviar JSON inválido | 400 | 400 | Exitosa |
| 9 | Método no permitido | 405 | 405 | Exitosa |
| 10 | Actualizar dispositivo inexistente | 404 | 404 | Exitosa |

Para actualizar y eliminar se usó el dispositivo con ID 7, creado durante la prueba de registro,
para no alterar los datos originales.

## Resultados y conclusiones
Se comprobó que la API responde correctamente en las cinco operaciones CRUD y que los errores se
manejan de forma controlada, con respuestas en JSON y el código HTTP adecuado. El sistema integra
la infraestructura simulada en GNS3, los scripts de Python, el archivo de datos JSON y la API REST.

Como mejoras futuras se proponen agregar autenticación a la API, reemplazar el archivo JSON por una
base de datos y conectar la API directamente con los dispositivos de la red simulada.