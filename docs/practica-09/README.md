# Sistema de Automatización y Gestión de Infraestructura de Red

## Problema que busca resolver
La administración manual de múltiples routers y switches mediante consola CLI es propensa a errores humanos, consume mucho tiempo y dificulta mantener actualizado el inventario y estado operativo de la topología.

## Objetivo general
Integrar una infraestructura de red simulada en GNS3 con scripts de automatización en Python, almacenamiento estructurado en JSON y una API REST desarrollada en Flask para gestionar de forma centralizada y validada los dispositivos de red.

## Arquitectura y componentes
* **Infraestructura simulada (GNS3):** Topologías con enrutamiento OSPF, enlaces punto a punto y segmentación LAN/Multi-LAN (`R1`, `R1-CORE`, `R1-LAN`, `R1-MULTILAN`, `Switch1`).
* **Automatización con Python (`src/`):** Módulo `gestion_datos.py` para lectura, búsqueda y validación de inventario.
* **Persistencia de datos (`data/dispositivos.json`):** Archivo JSON que almacena el inventario y estado de cada nodo.
* **API REST (`src/api/app.py`):** Servidor backend en Flask que expone operaciones CRUD y manejo controlado de errores HTTP (`400`, `404`, `405`).
* **Pruebas (`tests/` y `docs/practica-09/`):** Pruebas unitarias con `unittest` (8 casos) y pruebas funcionales/de error en Postman (9 casos).

## Herramientas utilizadas
Python 3, Flask, `unittest`, GNS3, Postman, JSON, Git y GitHub.

## Instrucciones de instalación y ejecución
1. Clonar el repositorio:
   ```bash
   git clone https://github.com.git
   cd automatizacion-redes
   ```
2. Instalar dependencias y ejecutar pruebas unitarias:
   ```bash
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   .venv\Scripts\python.exe -m unittest discover -s tests -v
   ```
3. Iniciar el servidor API Flask:
   ```bash
   .venv\Scripts\python.exe src/api/app.py
   ```
   La API estará disponible en `http://127.0.0.1:5000`.

## Descripción de los scripts
* `src/gestion_datos.py`: Contiene las funciones `cargar_dispositivos()`, `buscar_dispositivo()` y `validar_dispositivo()`.
* `src/api/app.py`: Implementa la API REST en Flask con rutas CRUD (`/api/dispositivos`) y manejadores de errores HTTP (`400`, `404`, `405`).
* `tests/test_gestion_datos.py`: Suite de 8 pruebas unitarias automatizadas para validar la integridad de los datos.

## Endpoints de la API

| Método | Endpoint | Descripción | Códigos HTTP |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica el estado activo del servidor API | `200` |
| `GET` | `/api/dispositivos` | Consulta todos los dispositivos registrados | `200` |
| `GET` | `/api/dispositivos/<id>` | Consulta un dispositivo específico por su ID | `200`, `404` |
| `POST` | `/api/dispositivos` | Valida y registra un nuevo dispositivo | `201`, `400` |
| `PUT` | `/api/dispositivos/<id>` | Actualiza los parámetros de un dispositivo | `200`, `400`, `404` |
| `DELETE` | `/api/dispositivos/<id>` | Elimina un dispositivo del inventario | `200`, `404` |

## Pruebas realizadas
Se validó el sistema completo mediante Postman en la colección **Proyecto Integrador - Automatización de Redes**, comprobando las 5 operaciones CRUD exitosas y 4 escenarios de error controlado (recurso inexistente, campos faltantes, JSON mal formado y método HTTP no permitido). Las evidencias gráficas se encuentran en `docs/practica-09/`.

## Conclusiones individuales

### Angel Guadalupe Flores Cuellar
En esta práctica final realizamos la validación integral del sistema mediante **Postman**, comprobando tanto el flujo normal de operaciones CRUD como la respuesta controlada de nuestra API en **Flask** ante escenarios de fallo. Implementamos manejadores de error específicos para devolver mensajes claros en **JSON** junto con códigos HTTP adecuados: `404 Not Found` para identificadores inexistentes, `400 Bad Request` para datos incompletos o JSON mal formado, y `405 Method Not Allowed` mediante `@app.errorhandler(405)` cuando se emplea un método no soportado en una ruta. El principal reto técnico fue estandarizar las respuestas de error para que el servidor nunca devolviera páginas HTML genéricas ni se detuviera inesperadamente; resolverlo demuestra cómo una API robusta y bien validada garantiza la confiabilidad y escalabilidad en la automatización de infraestructuras de red.

### Coral Guadalupe García Camacho
A lo largo de esta actividad consolidamos la integración de todos los componentes del proyecto: las topologías simuladas en **GNS3**, los scripts de procesamiento en **Python**, el almacenamiento persistente en `data/dispositivos.json` y la API REST construida con **Flask**. A través de la colección de pruebas en **Postman**, verificamos cada endpoint (`GET`, `POST`, `PUT` y `DELETE`) asegurando que los códigos de estado HTTP y la estructura de los mensajes **JSON** cumplieran con las especificaciones técnicas. Uno de los mayores retos fue revisar la estructura completa del repositorio y garantizar que las rutas funcionaran de forma portable sin depender de directorios locales; esta experiencia confirma que las pruebas sistemáticas y el control de versiones en GitHub son indispensables para entregar soluciones de red listas para producción.

### Yatana Alexandra Nieto
El desarrollo de esta práctica permitió evaluar la resiliencia y calidad de nuestra API REST sometiendo cada ruta a pruebas funcionales y de error en **Postman**. Comprobamos que el sistema no solo ejecuta correctamente el ciclo completo de gestión de dispositivos sobre `data/dispositivos.json`, sino que también valida las entradas del cliente antes de procesarlas, respondiendo con `400 Bad Request`, `404 Not Found` o `405 Method Not Allowed` según corresponda. Aunque enfrentamos dificultades iniciales al diferenciar entre errores de sintaxis en el cuerpo JSON y solicitudes con campos faltantes, ajustar las validaciones en `src/api/app.py` nos permitió lograr un comportamiento predecible y seguro, reafirmando la importancia de automatizar y documentar todo el flujo de administración de red.

### Paola Berenice Vega Montemayor
Durante esta etapa de cierre integramos y validamos el sistema completo de automatización, utilizando **Postman** para ejecutar los nueve escenarios de prueba definidos sobre los endpoints de nuestra API en **Flask**. Verificamos que la persistencia en `data/dispositivos.json` se mantuviera íntegra tras las operaciones de creación, actualización y eliminación, al tiempo que protegimos el servidor frente a peticiones inválidas mediante respuestas estructuradas en **JSON** y códigos HTTP estandarizados. El mayor desafío fue organizar la documentación técnica en el archivo `README.md` y consolidar todas las evidencias del repositorio; superarlo evidencia el valor de combinar programación, pruebas y documentación clara para modernizar la gestión de infraestructuras digitales.