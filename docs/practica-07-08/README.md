# Práctica 07 - 08: Gestión de Datos, API REST y Pruebas Unitarias

## 1. Objetivo de la actividad
Desarrollar funciones en Python para la lectura, consulta y validación de un inventario de dispositivos de red en formato JSON, implementar pruebas unitarias automatizadas con `unittest`, comparar formatos de intercambio de datos (JSON, YAML y XML) y diseñar la estructura de endpoints de una API REST.

## 2. Descripción de los datos utilizados
Los datos provienen de las topologías implementadas previamente en GNS3 (`data/dispositivos.json`) e incluyen los siguientes atributos por equipo:
* `id`: Identificador numérico único del dispositivo.
* `nombre`: Nombre asignado en la topología (`R1`, `R1-CORE`, `R1-LAN`, `R1-MULTILAN`, `Switch1`).
* `tipo`: Categoría del equipo (`Router` o `Switch`).
* `ip`: Dirección IP configurada en la interfaz principal.
* `estado`: Estado operativo (`Activo` o `Inactivo`).
* `ubicacion`: Proyecto o segmento de red al que pertenece.

## 3. Explicación de los formatos JSON, YAML y XML
* **JSON (JavaScript Object Notation):** Formato ligero basado en pares clave-valor y listas. Es el estándar en APIs REST y cuenta con soporte nativo en Python (`json`), por lo que fue seleccionado como formato principal para el proyecto.
* **YAML (YAML Ain't Markup Language):** Formato de alta legibilidad humana que utiliza sangría (indentación) en lugar de llaves o etiquetas; ampliamente usado en archivos de configuración y *playbooks* de Ansible.
* **XML (eXtensible Markup Language):** Lenguaje de marcado estructurado mediante etiquetas de apertura y cierre; utilizado en sistemas empresariales y protocolos tradicionales como NETCONF.

*(Los ejemplos de representación del dispositivo `R1` en los tres formatos se encuentran en la carpeta `formatos-datos/`).*

## 4. Descripción de las funciones desarrolladas (`src/gestion_datos.py`)
* **`cargar_dispositivos(ruta)`:** Recibe la ruta del archivo JSON, lo abre con codificación UTF-8 y devuelve la lista de diccionarios con los dispositivos registrados.
* **`buscar_dispositivo(dispositivos, identificador)`:** Recibe la lista de dispositivos y un `id`; recorre el inventario y devuelve el diccionario del equipo coincidente o `None` si no existe.
* **`validar_dispositivo(dispositivo)`:** Recibe un diccionario de dispositivo y comprueba que contenga los campos obligatorios (`nombre`, `tipo`, `ip`, `estado`), que sean cadenas de texto (`str`) y que no estén vacíos. Devuelve `True` o `False`.

## 5. Explicación de las pruebas unitarias (`tests/test_gestion_datos.py`)
Se implementaron **8 pruebas unitarias** utilizando el módulo estándar `unittest` de Python (5 pruebas base y 3 pruebas adicionales) para validar:
1. Búsqueda de un dispositivo existente por su ID (`test_buscar_dispositivo_existente`).
2. Búsqueda de un ID inexistente devolviendo `None` (`test_buscar_dispositivo_inexistente`).
3. Validación exitosa de un dispositivo con todos sus campos correctos (`test_validar_dispositivo_correcto`).
4. Rechazo de un dispositivo con campos faltantes (`test_validar_dispositivo_incompleto`).
5. Carga correcta de datos desde un archivo JSON temporal (`test_cargar_dispositivos`).
6. Rechazo cuando el campo `nombre` contiene solo espacios en blanco (`test_validar_nombre_vacio`).
7. Rechazo cuando el campo `ip` está vacío (`test_validar_ip_vacia`).
8. Rechazo cuando un campo tiene un tipo de dato incorrecto, como un número en lugar de texto (`test_validar_campo_tipo_incorrecto`).

## 6. Comandos utilizados para ejecutar las pruebas
Para ejecutar la prueba manual de carga y consulta:
```bash
python src/prueba_gestion.py
```

Para ejecutar la suite completa de pruebas unitarias desde la raíz del proyecto:
```bash
python -m unittest discover -s tests -v
```

## 7. Resultados obtenidos
* Se creó el inventario estructurado `data/dispositivos.json` con los 5 equipos reales de las topologías en GNS3 (`R1`, `R1-CORE`, `R1-LAN`, `R1-MULTILAN` y `Switch1`).
* Las funciones `cargar_dispositivos()`, `buscar_dispositivo()` y `validar_dispositivo()` operan correctamente y fueron verificadas tanto manualmente (`src/prueba_gestion.py`) como mediante pruebas automatizadas.
* Se ejecutaron las **8 pruebas unitarias** en `tests/test_gestion_datos.py`, finalizando todas satisfactoriamente (`Ran 8 tests in 0.011s - OK`).

## 8. Conceptos fundamentales de API REST
* **API (Application Programming Interface):** Interfaz que permite la comunicación e intercambio de datos entre distintos sistemas de software.
* **REST (Representational State Transfer):** Estilo de arquitectura basado en el protocolo HTTP, sin estado (*stateless*), que utiliza formatos ligeros como JSON para intercambiar información.
* **Recurso y Endpoint:** Un recurso es la entidad gestionada por la API (los dispositivos de red), y el endpoint es la URL específica donde se accede a dicho recurso (por ejemplo, `/api/dispositivos`).
* **Protocolo HTTP:** Protocolo de comunicación cliente-servidor basado en solicitudes (*Request*) y respuestas (*Response*) acompañadas de códigos de estado (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`, `500 Internal Server Error`).

| Método HTTP | Operación | Aplicación en el proyecto |
| :--- | :--- | :--- |
| `GET` | Consultar | Obtener la lista de dispositivos o consultar uno por ID. |
| `POST` | Crear | Registrar un nuevo dispositivo en el inventario. |
| `PUT` | Actualizar | Modificar la información o estado de un dispositivo existente. |
| `DELETE` | Eliminar | Eliminar un dispositivo del inventario. |

## 9. Tabla de endpoints propuestos
Recurso principal: **`/api/dispositivos`**

| Método | Endpoint | Función | Códigos HTTP esperados |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/dispositivos` | Consultar todos los dispositivos registrados. | `200 OK` / `500 Internal Server Error` |
| `GET` | `/api/dispositivos/1` | Consultar un dispositivo específico por ID. | `200 OK` / `404 Not Found` |
| `POST` | `/api/dispositivos` | Registrar un nuevo dispositivo previa validación. | `201 Created` / `400 Bad Request` |
| `PUT` | `/api/dispositivos/1` | Actualizar los datos de un dispositivo existente. | `200 OK` / `400 Bad Request` / `404 Not Found` |
| `DELETE` | `/api/dispositivos/1` | Eliminar un dispositivo del inventario por ID. | `200 OK` / `404 Not Found` |


## 10. Conclusiones del equipo

### Angel Guadalupe Flores Cuellar
En esta práctica comprobé que estructurar la información de los dispositivos de red es clave para automatizar tareas sin depender de configuraciones manuales propensas a fallos. El uso de JSON resulta muy conveniente porque mantiene un orden claro mediante pares clave-valor y se integra directamente con Python sin librerías adicionales. Además, comprendí que mientras una API es cualquier interfaz de comunicación entre programas, una API REST aplica los estándares del protocolo HTTP (métodos y códigos de estado) sobre recursos específicos. Finalmente, implementar pruebas unitarias nos permitió validar cada función de forma aislada, evitando errores de ruta o datos incompletos antes de dar el salto a una aplicación web con Flask.

### Coral Guadalupe Garcia Camacho
A lo largo de la práctica aprendí que organizar los datos de los equipos en un archivo estructurado facilita tanto su consulta como la escalabilidad del proyecto. Elegir JSON frente a otros formatos como XML o YAML agiliza mucho el desarrollo en Python, ya que es ligero, legible y nativo en el lenguaje. También quedó clara la diferencia entre una API general y una API REST, donde esta última organiza las operaciones mediante rutas y métodos HTTP como `GET`, `POST`, `PUT` y `DELETE`. Al ejecutar las pruebas unitarias con `unittest` enfrentamos pequeños detalles con las rutas de archivos y validaciones de campos vacíos, lo que demostró lo importante que es verificar cada módulo por separado antes de integrarlo en una API completa.

### Yatana Alexandra Nieto
El desarrollo de esta actividad me permitió entender la importancia de contar con un inventario estructurado para gestionar routers y switches de manera ordenada y confiable. El formato JSON aporta gran rapidez y compatibilidad para intercambiar información entre scripts y servicios web. Asimismo, distinguí que una API es el mecanismo general de comunicación entre aplicaciones, mientras que una API REST sigue una arquitectura basada en HTTP y recursos sin estado. Ejecutar pruebas unitarias fue fundamental para asegurarnos de que la búsqueda y validación de dispositivos respondieran bien incluso ante datos erróneos, confirmando que probar cada función individualmente previene fallos mayores al construir la API en Flask.

### Paola Berenice Vega Montemayor
Con esta práctica reforcé la utilidad de almacenar los parámetros de red en estructuras estandarizadas en lugar de texto plano, permitiendo reutilizar la información fácilmente. JSON destaca por su equilibrio entre simplicidad visual y rapidez de procesamiento en Python para el intercambio de datos. Por otro lado, entendí que a diferencia de una API tradicional, una API REST aprovecha directamente los métodos y códigos de respuesta de HTTP para manipular recursos definidos. Realizar pruebas unitarias nos ayudó a detectar y corregir a tiempo posibles errores en la validación de campos antes de conectar nuestras funciones con un servidor Flask en las siguientes etapas.