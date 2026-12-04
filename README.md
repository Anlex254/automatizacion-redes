# Mi estación de automatización de redes

## 1. Datos del equipo

**Asignatura:** Automatización de Infraestructura Digital I

**Práctica:** 01 - Mi estación de automatización de redes

**Grupo:** 3IRI2V

**Fecha:** 4/10/2026

**Integrantes:**
- Angel Guadalupe Flores Cuellar
- Coral Guadalupe Garcia Camacho
- Paola Berenice Vega Montemayor
- Yatana Alexandra Nieto

---

## 2. Propósito de la práctica

El propósito de esta práctica fue preparar una estación de trabajo para la automatización de redes mediante la instalación, configuración y verificación de diferentes herramientas de desarrollo, control de versiones, pruebas de servicios, virtualización y laboratorio de redes.

La práctica permitió preparar el entorno necesario para desarrollar posteriormente scripts y realizar actividades de automatización de infraestructura digital.

---

## 3. Herramientas instaladas

Durante la práctica se instalaron y configuraron las siguientes herramientas:

- Python
- Visual Studio Code
- Extensión de Python para Visual Studio Code
- Entorno virtual de Python
- Git
- GitHub
- Postman
- OpenConnect
- Docker Desktop
- WSL 2
- Ubuntu
- GNS3 GUI
- GNS3 VM
- VMware Workstation

---

## 4. Configuración realizada

Durante la práctica se realizaron las siguientes actividades:

### Entorno de programación

- Se instaló Python 3.
- Se verificó la versión de Python desde la terminal.
- Se instaló Visual Studio Code.
- Se instaló la extensión de Python para Visual Studio Code.
- Se seleccionó el intérprete de Python.
- Se creó la carpeta de trabajo del proyecto.
- Se creó y configuró un entorno virtual de Python.
- Se creó el archivo `hola_mundo.py`.
- Se ejecutó el programa "Hola Mundo" desde Visual Studio Code.

### Herramientas de desarrollo colaborativo

- Se instaló Git.
- Se configuró la identidad de Git mediante nombre de usuario y correo electrónico.
- Se creó el repositorio del proyecto en GitHub.
- Se instaló Postman para realizar pruebas de APIs.
- Se instaló OpenConnect.
- Se instaló Docker Desktop.

### Docker y WSL

- Se comprobó la instalación de Docker mediante el comando `docker --version`.
- Se habilitaron los componentes necesarios de Windows para utilizar WSL y Virtual Machine Platform.
- Se instaló una distribución Ubuntu mediante WSL 2.
- Se realizaron las configuraciones necesarias para utilizar Docker.

### Laboratorio virtual de redes

- Se instaló GNS3.
- Se descargó la GNS3 VM.
- Se instaló VMware Workstation.
- Se importó la GNS3 VM en VMware Workstation.
- Se configuró GNS3 GUI para utilizar la GNS3 VM.
- Se verificó que la GNS3 VM iniciara correctamente.
- Se comprobó la integración entre GNS3 GUI y la GNS3 VM.

---

## 5. Verificación del entorno

Se realizaron diferentes pruebas para comprobar que las herramientas instaladas funcionaran correctamente.

Entre las verificaciones realizadas se encuentran:

- Comprobación de la versión de Python.
- Inicio de Visual Studio Code.
- Verificación del intérprete de Python en Visual Studio Code.
- Activación y funcionamiento del entorno virtual.
- Ejecución del programa `hola_mundo.py`.
- Comprobación de la versión de Git.
- Comprobación de la identidad configurada en Git.
- Creación y disponibilidad del repositorio en GitHub.
- Verificación de Postman.
- Verificación de OpenConnect.
- Comprobación de la instalación de Docker.
- Configuración de WSL 2.
- Inicio de GNS3.
- Inicio de la GNS3 VM.
- Funcionamiento de VMware Workstation.
- Importación de la GNS3 VM en VMware Workstation.
- Integración de GNS3 GUI con la GNS3 VM.

Las evidencias de estas comprobaciones se encuentran en:

`docs/practica-01/evidencias/`

---

## 6. Estructura del proyecto

El proyecto se organizó de la siguiente manera:

```text
automatizacion-redes/
│
├── README.md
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
    └── practica-01/
        └── evidencias/
            ├── 01-python.png
            ├── 02-vscode.png
            ├── 03-python-vscode.png
            ├── 04-entorno-virtual.png
            ├── 05-hola-mundo.png
            ├── 06-git.png
            ├── 07-git-identidad.png
            ├── 08-github.png
            ├── 09-postman.png
            ├── 10-openconnect.png
            ├── 11-docker.png
            ├── 12-gns3.png
            ├── 13-gns3-vm.png
            ├── 14-vmware.png
            ├── 15-importacion-gns3-vm.png
            └── 16-integracion-gns3.png
```

## 7. Problemas encontrados y soluciones

Durante la instalación y configuración de la estación de automatización se presentaron los siguientes problemas:

- **Docker Desktop no podía iniciar:** Aunque `docker --version` reconocía correctamente Docker, al ejecutar `docker run hello-world` se presentó un error indicando que no era posible conectarse al motor de Docker. Docker Desktop mostraba el mensaje **"Virtualization support not detected"**.

  **Solución:** Se verificó que la virtualización del procesador estuviera habilitada desde el Administrador de tareas. Posteriormente se identificó un problema con WSL, por lo que se habilitaron los componentes **Windows Subsystem for Linux** y **Virtual Machine Platform** mediante PowerShell. Después de reiniciar el equipo, se instaló Ubuntu mediante WSL 2 y se inició nuevamente Docker Desktop. Finalmente, se ejecutó `docker run hello-world` y se comprobó que Docker podía ejecutar correctamente un contenedor.

- **GNS3 VM no podía iniciar en VMware:** Se presentó un error relacionado con la virtualización anidada y VT-x/EPT.

  **Solución:** Se revisó la configuración de virtualización del equipo y de VMware Workstation. También se verificó que la virtualización estuviera habilitada en el firmware del equipo.

- **Error de contadores de rendimiento virtualizados (VPMC):** VMware mostró un error relacionado con los contadores de rendimiento virtualizados.

  **Solución:** Se deshabilitó la opción **Virtualize CPU performance counters** en la configuración de la máquina virtual de GNS3.

- **Seguridad basada en virtualización (VBS):** Windows tenía habilitada la seguridad basada en virtualización, lo que impedía que VMware utilizara correctamente la virtualización.

  **Solución:** Se deshabilitó la seguridad basada en virtualización y se reinició el equipo. Posteriormente, se verificó que VBS apareciera como **No habilitado**.

- **`vmrun.exe` era bloqueado por Windows Defender:** GNS3 no podía comunicarse correctamente con VMware porque Windows Defender bloqueaba `vmrun.exe`.

  **Solución:** Se permitió `vmrun.exe` mediante la opción de aplicaciones permitidas en el acceso controlado a carpetas de Windows Defender.

- **Integración de GNS3 con VMware:** Después de solucionar los problemas anteriores, se verificó que la GNS3 VM pudiera iniciarse correctamente y que GNS3 reconociera tanto la GNS3 VM como el servidor local.

## 8. Conclusiones

La práctica nos permitió preparar y configurar una estación de trabajo para realizar actividades de automatización de redes. Se instalaron y verificaron herramientas como Python, Visual Studio Code, Git, GitHub, Postman, OpenConnect, Docker y GNS3.

Durante el proceso se presentaron problemas relacionados principalmente con Docker, la virtualización de Windows y la integración entre GNS3 y VMware. La solución de estos problemas permitió comprender mejor la relación entre las diferentes herramientas y los requisitos de virtualización necesarios para su funcionamiento.

Finalmente, se logró configurar correctamente el entorno de trabajo y comprobar la integración de GNS3 con la GNS3 VM mediante VMware Workstation, dejando la estación preparada para futuras prácticas de automatización de infraestructura digital.

## Avance del proyecto integrador

### Práctica 1
Preparación de la estación de automatización de redes.  
Estado: Completada.

### Práctica 2
Construcción de la red simulada en GNS3.  
Estado: Completada.

Infraestructura construida:
- Topología básica PC-Switch-PC.
- Topología con dos routers y un switch multicapa.
- Direccionamiento IP.
- Conectividad entre dispositivos.
- Protocolo OSPF.
- Verificación de tablas de enrutamiento.

### Práctica 3
Primer programa de Python para representar información de dispositivos.

Estado: Completada.

Se desarrolló un programa en Python capaz de representar y mostrar información básica de los dispositivos de la infraestructura simulada.

El programa utiliza listas, diccionarios, ciclos, estructuras condicionales y funciones para organizar y procesar la información de R1, R2 y S1.

### Práctica 4 - Exploración de comunidades, documentación y recursos de colaboración

**Estado:** Completada.

En esta práctica investigamos diferentes recursos de documentación y comunidades relacionados con Python, GNS3 y la automatización de redes.

También organizamos una base de información con recursos que nos pueden servir para buscar soluciones cuando tengamos dudas o problemas durante las siguientes prácticas.

### Práctica 5 - Primer script en Python para la automatización de redes

**Estado:** Completada.

En esta práctica implementamos nuestro primer script de automatización en Python (`src/automatizacion_telnet.py`) utilizando la librería `telnetlib` desde el contenedor Network Automation Container (NAC) en GNS3.

El programa se conecta de forma remota vía Telnet al router `R1` (Cisco IOSv) para configurar automáticamente interfaces Loopback (`Loopback0` y `Loopback1`) y habilitar el protocolo de enrutamiento dinámico OSPF.

**Próximo paso:** Desarrollar múltiples scripts en Python para automatizar la configuración de distintas topologías de red (dos routers, redes LAN e interconexión de subredes).

### Práctica 6 - Más scripts en Python para la automatización de redes

**Estado:** Completada.

En esta práctica desarrollamos y validamos tres scripts independientes en Python (`src/practica_06/`) utilizando `telnetlib` y `getpass` desde el contenedor *Network Automation Container (NAC)* en GNS3 para automatizar distintas topologías de red:

- **Topología 1 (`topologia_1_routers.py`):** Comunicación punto a punto entre dos routers (`R1-CORE` y `R2`), configurando direccionamiento IP y verificando interfaces activas.
- **Topología 2 (`topologia_2_lan.py`):** Aprovisionamiento de una red LAN (`R1-LAN`), configurando la puerta de enlace (*gateway*) para el segmento local y validando la interfaz.
- **Topología 3 (`topologia_3_dos_redes.py`):** Interconexión de dos segmentos LAN independientes en un mismo enrutador (`R1-MULTILAN`) y verificación de rutas directamente conectadas.

La documentación completa y las evidencias de ejecución se encuentran organizadas en `docs/practica-06/`.

## Práctica 7 y 8 - Gestión de datos, API REST y pruebas unitarias

Estado: Completada.

En esta práctica desarrollamos el módulo de gestión de datos en Python (`src/gestion_datos.py`), estructuramos el inventario de dispositivos de red en formato JSON (`data/dispositivos.json`), implementamos pruebas unitarias automatizadas con `unittest` (`tests/test_gestion_datos.py`) y diseñamos los endpoints de una API REST.

Actividades realizadas:

* **Inventario estructurado (`data/dispositivos.json`):** Almacenamiento de los dispositivos de nuestra red (`R1`, `R1-CORE`, `R1-LAN`, `R1-MULTILAN` y `Switch1`) con sus atributos principales.
* **Módulo de gestión (`src/gestion_datos.py`):** Implementación de las funciones `cargar_dispositivos()`, `buscar_dispositivo()` y `validar_dispositivo()`.
* **Pruebas unitarias (`tests/test_gestion_datos.py`):** Creación y ejecución de 8 casos de prueba (5 base y 3 adicionales) validando carga, consulta y manejo de datos inválidos.
* **Documentación y diseño REST (`docs/practica-07/README.md`):** Comparación de formatos (JSON, YAML y XML), investigación de fundamentos HTTP/REST y diseño de los endpoints `/api/dispositivos`.

Comando de ejecución de pruebas:

```bash
python -m unittest discover -s tests -v
```

### Práctica 9 y 10 - Desarrollo de una API REST con Flask para la gestión de dispositivos de red

**Estado:** Completada.

En esta práctica implementamos una API RESTful funcional en Python utilizando el microframework **Flask** (`src/api/app.py`) para administrar el inventario de dispositivos de red mediante operaciones CRUD completas (`GET`, `POST`, `PUT` y `DELETE`), garantizando la persistencia directa en `data/dispositivos.json`.

Actividades realizadas:

* **Entorno y dependencias (`requirements.txt`):** Activación del entorno virtual `.venv`, instalación de Flask y actualización de dependencias del proyecto.
* **API RESTful (`src/api/app.py`):** Implementación de los endpoints `/`, `/api/dispositivos` y `/api/dispositivos/<id>` con validación de campos obligatorios y códigos de respuesta HTTP (`200`, `201`, `400`, `404`).
* **Pruebas CRUD y persistencia (`data/dispositivos.json`):** Validación de consultas en navegador y operaciones `POST`, `PUT` y `DELETE` vía `curl`, comprobando que los cambios se conservan en disco tras reiniciar el servidor.
* **Pruebas unitarias (`tests/test_gestion_datos.py`):** Ejecución de la suite existente con `unittest`, confirmando que todas las funciones de lectura, búsqueda y validación mantienen su funcionamiento (`OK`).
* **Documentación y evidencias (`docs/practica-08/`):** Documentación técnica de los endpoints y ejemplos en [`docs/practica-08/README.md`](docs/practica-08/README.md) junto con sus evidencias de ejecución en [`docs/practica-08/evidencias/`](docs/practica-08/evidencias/).

Comando de ejecución de la API:

```bash
python src/api/app.py
```

### Práctica 11 y 12 – Pruebas, validación y presentación del sistema de automatización

**Estado:** Completada.

En esta práctica final se realizó la validación integral del sistema de automatización mediante **Postman**, verificando tanto las operaciones CRUD completas como el manejo controlado de errores HTTP en nuestra API REST desarrollada con **Flask** (`src/api/app.py`).

Actividades realizadas:

* **Colección de pruebas en Postman (`Proyecto Integrador - Automatización de Redes`):** Ejecución y documentación de 9 casos de prueba (5 operaciones CRUD exitosas y 4 escenarios de error controlado).
* **Mejora y manejo de errores en la API (`src/api/app.py`):** Implementación de respuestas estandarizadas en formato **JSON** y códigos de estado HTTP adecuados: `404 Not Found` para dispositivos inexistentes, `400 Bad Request` para datos incompletos o JSON mal formado, y `405 Method Not Allowed` mediante `@app.errorhandler(405)` para métodos HTTP no soportados.
* **Revisión integral del repositorio:** Verificación de la estructura modular (`data/`, `src/`, `tests/`, `docs/`), portabilidad mediante rutas relativas (`pathlib`) y ejecución de las 8 pruebas unitarias con `unittest`.
* **Evidencias y documentación (`docs/practica-09/`):** Almacenamiento de las capturas de validación de Postman y actualización de la documentación final del proyecto.

Comando de ejecución de la API:

```bash
.venv\Scripts\python.exe src/api/app.py
```