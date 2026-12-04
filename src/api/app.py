import json
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)

# Localizar el archivo data/dispositivos.json desde src/api/app.py
RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)

def cargar_dispositivos():
    """Lee los dispositivos almacenados en JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False
        )

# --- Manejador global de Error 405 (Método no permitido) ---
@app.errorhandler(405)
def metodo_no_permitido(error):
    return jsonify({
        "error": "Método no permitido",
        "mensaje": "El método HTTP utilizado no está permitido para este endpoint"
    }), 405

# Ruta principal (comprobación del servidor)
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    }), 200

# A. READ: Consultar todos los dispositivos
@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200

# B. READ: Consultar un dispositivo por ID
@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200
    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": "No existe un dispositivo con el identificador solicitado"
    }), 404

# C. CREATE: Registrar un nuevo dispositivo
@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json(silent=True)
    if not isinstance(nuevo, dict):
        return jsonify({
            "error": "Formato de datos incorrecto",
            "mensaje": "El cuerpo de la solicitud no es un objeto JSON válido"
        }), 400

    campos = ["nombre", "tipo", "ip", "estado"]
    for campo in campos:
        if campo not in nuevo or not isinstance(nuevo[campo], str) or not nuevo[campo].strip():
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": "Los campos nombre, tipo, ip y estado son obligatorios"
            }), 400

    dispositivos = cargar_dispositivos()
    nuevo["id"] = max([d["id"] for d in dispositivos], default=0) + 1
    nuevo.setdefault("ubicacion", "Sin ubicacion asignada")

    dispositivos.append(nuevo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201

# D. UPDATE: Actualizar la información de un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify({
            "error": "Formato de datos incorrecto",
            "mensaje": "El cuerpo de la solicitud no es un objeto JSON válido"
        }), 400

    campos = ["nombre", "tipo", "ip", "estado"]
    for campo in campos:
        if campo not in datos or not isinstance(datos[campo], str) or not datos[campo].strip():
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": "Los campos nombre, tipo, ip y estado son obligatorios"
            }), 400

    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo["nombre"] = datos["nombre"]
            dispositivo["tipo"] = datos["tipo"]
            dispositivo["ip"] = datos["ip"]
            dispositivo["estado"] = datos["estado"]
            if "ubicacion" in datos:
                dispositivo["ubicacion"] = datos["ubicacion"]
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": "No existe un dispositivo con el identificador solicitado"
    }), 404

# E. DELETE: Eliminar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente"
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": "No existe un dispositivo con el identificador solicitado"
    }), 404

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )