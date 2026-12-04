# API REST para la Gestión de Dispositivos de Red

## 1. Objetivo de la API
Desarrollar una API RESTful utilizando Python y el microframework Flask que permita administrar el inventario de dispositivos de red (routers, switches, etc.) mediante operaciones CRUD, persistiendo la información en un archivo JSON local.

## 2. Tecnologías utilizadas
* **Lenguaje:** Python 3.11+
* **Framework Web:** Flask
* **Formato de intercambio y almacenamiento:** JSON
* **Pruebas:** `unittest` (biblioteca estándar de Python) y `curl`
* **Control de versiones:** Git y GitHub

## 3. Estructura de archivos
```text
automatizacion-redes/
├── data/
│   └── dispositivos.json       # Base de datos local en formato JSON
├── docs/
│   └── practica-08/
│       └── README.md           # Documentación técnica de la API
├── src/
│   └── api/
│       └── app.py              # Código fuente de la API REST en Flask
├── tests/                      # Pruebas unitarias del proyecto
└── requirements.txt            # Dependencias del entorno virtual
```

## 4. Instrucciones para instalar dependencias
1. Activar el entorno virtual en Windows:
   ```cmd
   .venv\Scripts\activate
   ```
2. Instalar las dependencias del proyecto:
   ```cmd
   pip install -r requirements.txt
   ```

## 5. Instrucciones para ejecutar Flask
Con el entorno virtual activo, iniciar el servidor de desarrollo desde la raíz del proyecto:
```cmd
python src/api/app.py
```
El servidor quedará escuchando en `http://127.0.0.1:5000`.

## 6. Descripción de cada endpoint

| Método HTTP | Ruta | Descripción | Código de éxito |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica que el servidor de la API esté activo. | `200 OK` |
| `GET` | `/api/dispositivos` | Obtiene la lista completa de dispositivos registrados. | `200 OK` |
| `GET` | `/api/dispositivos/<id>` | Consulta un dispositivo específico mediante su ID. | `200 OK` / `404 Not Found` |
| `POST` | `/api/dispositivos` | Registra un nuevo dispositivo en el archivo JSON. | `201 Created` / `400 Bad Request` |
| `PUT` | `/api/dispositivos/<id>` | Actualiza los datos de un dispositivo existente. | `200 OK` / `404 Not Found` |
| `DELETE` | `/api/dispositivos/<id>` | Elimina un dispositivo existente del inventario. | `200 OK` / `404 Not Found` |

## 7. Explicación de las operaciones CRUD
* **Create (Crear - `POST`):** Recibe un objeto JSON con `nombre`, `tipo`, `ip` y `estado`, valida que no existan campos vacíos, asigna automáticamente el siguiente `id` disponible y guarda el registro en `data/dispositivos.json`.
* **Read (Leer - `GET`):** Lee el contenido actual de `data/dispositivos.json` y devuelve todos los registros o filtra un único dispositivo por su identificador numérico.
* **Update (Actualizar - `PUT`):** Busca el dispositivo por su `id`, valida los nuevos datos enviados en el cuerpo JSON, sobrescribe sus atributos y actualiza el archivo en disco.
* **Delete (Eliminar - `DELETE`):** Localiza el dispositivo correspondiente al `id` indicado, lo remueve de la lista y guarda la versión actualizada del archivo JSON.

## 8. Ejemplos de solicitudes y respuestas

### Consultar todos los dispositivos (`GET /api/dispositivos`)
**Respuesta (`200 OK`):**
```json
[
    {
        "id": 1,
        "nombre": "R1",
        "tipo": "Router",
        "ip": "192.168.37.19",
        "estado": "Activo",
        "ubicacion": "Practica 06 - OSPF"
    }
]
```

### Registrar un dispositivo (`POST /api/dispositivos`)
**Solicitud:**
```json
{
    "nombre": "Router-Prueba",
    "tipo": "Router",
    "ip": "192.168.100.1",
    "estado": "Activo"
}
```
**Respuesta (`201 Created`):**
```json
{
    "mensaje": "Dispositivo registrado correctamente",
    "dispositivo": {
        "id": 6,
        "nombre": "Router-Prueba",
        "tipo": "Router",
        "ip": "192.168.100.1",
        "estado": "Activo"
    }
}
```

### Actualizar un dispositivo (`PUT /api/dispositivos/6`)
**Solicitud:**
```json
{
    "nombre": "Router-Prueba-Editado",
    "tipo": "Router",
    "ip": "192.168.100.2",
    "estado": "Inactivo"
}
```
**Respuesta (`200 OK`):**
```json
{
    "mensaje": "Dispositivo actualizado correctamente",
    "dispositivo": {
        "id": 6,
        "nombre": "Router-Prueba-Editado",
        "tipo": "Router",
        "ip": "192.168.100.2",
        "estado": "Inactivo"
    }
}
```

### Eliminar un dispositivo (`DELETE /api/dispositivos/6`)
**Respuesta (`200 OK`):**
```json
{
    "mensaje": "Dispositivo eliminado correctamente"
}
```

## 9. Evidencias de ejecución
Las capturas de pantalla correspondientes a la instalación de Flask, pruebas de los endpoints CRUD (`GET`, `POST`, `PUT`, `DELETE`), persistencia en `data/dispositivos.json` y ejecución de pruebas unitarias se encuentran almacenadas en la carpeta [`./evidencias/`](./evidencias/) y anexadas en el reporte técnico de la práctica.

## 10. Conclusiones individuales

### Angel Guadalupe Flores Cuellar
En esta práctica desarrollamos una API RESTful utilizando **Flask**, un microframework ligero de Python que gestiona las peticiones HTTP entrantes y las dirige hacia funciones específicas del servidor. Mediante los métodos HTTP implementamos las operaciones CRUD completas: `GET` para consultar el inventario, `POST` para registrar nuevos equipos, `PUT` para actualizar parámetros y `DELETE` para dar de baja dispositivos. La comunicación entre el cliente y la API se realiza intercambiando datos en formato **JSON** a través de solicitudes y respuestas HTTP, lo que estandariza la lectura de la información. Además, comprobamos que la persistencia en el archivo `data/dispositivos.json` asegura que los cambios permanezcan intactos incluso tras reiniciar el servidor. El principal reto fue validar correctamente que no se enviaran campos vacíos o incompletos; resolverlo demostró que contar con una API agiliza y automatiza la administración remota de la infraestructura de red.

### Coral Guadalupe García Camacho
A lo largo de esta práctica comprendí el funcionamiento de **Flask** como servidor web encargado de exponer rutas (endpoints) para interactuar con nuestros recursos de red. Al aplicar las operaciones CRUD mediante los protocolos HTTP (`GET` para lectura, `POST` para creación, `PUT` para modificación y `DELETE` para eliminación), logramos controlar el ciclo de vida de cada dispositivo registrado. El uso de **JSON** como formato de intercambio en las peticiones y respuestas HTTP facilita que cualquier aplicación o herramienta externa pueda consumir los datos de forma estructurada. Asimismo, vincular las rutas con la lectura y escritura directa en `dispositivos.json` garantiza la persistencia real de la información. Uno de los principales retos técnicos fue configurar correctamente las rutas relativas del proyecto y probar cada endpoint desde la terminal; sin embargo, esta experiencia confirma que las APIs son fundamentales para escalar y automatizar tareas repetitivas en redes.

### Yatana Alexandra Nieto
El desarrollo de esta práctica permitió implementar una API REST con **Flask**, herramienta que actúa como intermediario entre las solicitudes web del usuario y la lógica de programación en Python. A través de los métodos estándar de HTTP ejecutamos las cuatro operaciones CRUD: consultar registros existentes (`GET`), dar de alta nuevos nodos (`POST`), editar sus propiedades (`PUT`) y borrarlos (`DELETE`). Toda esta comunicación cliente-servidor se sostiene mediante mensajes HTTP con carga útil en **JSON**, un formato claro y universal para estructurar atributos como la IP, el tipo o el estado de cada equipo. Gracias al almacenamiento directo en `data/dispositivos.json`, verificamos que la información persiste de manera confiable después de detener y volver a arrancar la aplicación. Aunque enfrentamos dificultades iniciales al estructurar los directorios y verificar los códigos de estado HTTP (como `201` o `404`), el resultado evidencia cómo una API simplifica el monitoreo y control centralizado de una red.

### Paola Berenice Vega Montemayor
Durante esta actividad construimos una API RESTful apoyándonos en **Flask**, el cual funciona como un entorno de desarrollo web que interpreta URLs y métodos HTTP para ejecutar acciones sobre el inventario de red. Implementamos las operaciones CRUD de manera ordenada: `GET` para obtener la lista o un equipo por ID, `POST` para añadir registros, `PUT` para actualizar configuraciones y `DELETE` para eliminar elementos obsoletos. La interacción entre el cliente y el servidor ocurre mediante peticiones y respuestas HTTP formateadas en **JSON**, permitiendo una transferencia de datos rápida y sin ambigüedades. De igual forma, al guardar cada operación en `data/dispositivos.json`, aseguramos la persistencia de los datos frente a reinicios del servicio. El mayor desafío fue asegurar la integridad de los datos mediante validaciones previas antes de escribir en el archivo; superarlo nos deja ver el gran valor de las APIs para integrar y automatizar la gestión de dispositivos de red modernos.