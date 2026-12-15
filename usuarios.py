"""Servicios de usuarios e inicio de sesión (/Login)."""
from flask import Blueprint, current_app, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

from security import generar_token, requiere_token
from utils import a_json, id_mongo

usuarios = Blueprint("usuarios", __name__, url_prefix="/Login")

# Nunca se devuelve la contraseña en las respuestas.
SIN_CONTRASENA = {"Contraseña": 0}


def _coleccion():
    return current_app.config["DB"].Usuarios


@usuarios.get("/Conection")
def get_connection():
    return "¡Hola mundo conexión!"


@usuarios.post("/Insertar")
def insertar_usuario():
    data = (request.get_json(silent=True) or {}).get("data")
    if not isinstance(data, dict) or not data.get("Usuario") or not data.get("Contraseña"):
        return jsonify({"error": "Se esperaba 'data' con 'Usuario' y 'Contraseña'"}), 400
    if _coleccion().find_one({"Usuario": data["Usuario"]}):
        return jsonify({"error": "El usuario ya existe"}), 409
    data = dict(data)
    data["Contraseña"] = generate_password_hash(data["Contraseña"])
    usuario_id = _coleccion().insert_one(data).inserted_id
    return jsonify({"Usuario Insertado": str(usuario_id)}), 201


@usuarios.post("/Inicio")
def inicio_sesion():
    body = request.get_json(silent=True) or {}
    usuario = body.get("Usuario")
    contrasena = body.get("Contraseña")
    usuario_bd = _coleccion().find_one({"Usuario": usuario}) if usuario else None
    # Mismo mensaje si el usuario no existe o la contraseña es incorrecta,
    # para no revelar qué usuarios existen.
    if not usuario_bd or not contrasena or not check_password_hash(usuario_bd["Contraseña"], contrasena):
        return jsonify({"mensaje": "Usuario o contraseña incorrectos"}), 401
    token = generar_token(usuario, usuario_bd.get("Perfil"))
    return jsonify({"mensaje": "Inicio correcto", "token": token})


@usuarios.get("/Listar")
@requiere_token("Dependiente")
def consulta_general():
    return jsonify({"data": [a_json(u) for u in _coleccion().find({}, SIN_CONTRASENA)]})


@usuarios.post("/Usuario")
@requiere_token()
def consulta_usuario():
    usuario_id = (request.get_json(silent=True) or {}).get("_id")
    usuario = _coleccion().find_one({"_id": id_mongo(usuario_id)}, SIN_CONTRASENA)
    if not usuario:
        return jsonify({"message": "Usuario no encontrado"}), 404
    return jsonify({"message": "Usuario encontrado", "data": a_json(usuario)})


@usuarios.put("/Editar")
@requiere_token()
def editar_usuario():
    data = dict(request.get_json(silent=True) or {})
    usuario_id = data.pop("_id", None)
    if usuario_id is None or not data:
        return jsonify({"error": "Se esperaba '_id' y al menos un campo a cambiar"}), 400
    if "Contraseña" in data:
        data["Contraseña"] = generate_password_hash(data["Contraseña"])
    result = _coleccion().update_one({"_id": id_mongo(usuario_id)}, {"$set": data})
    if result.matched_count == 0:
        return jsonify({"message": "Usuario no encontrado"}), 404
    return jsonify({"message": "Usuario actualizado correctamente"})


@usuarios.delete("/Eliminar")
@requiere_token()
def eliminar_usuario():
    usuario_id = (request.get_json(silent=True) or {}).get("_id")
    result = _coleccion().delete_one({"_id": id_mongo(usuario_id)})
    if result.deleted_count == 0:
        return jsonify({"message": "Usuario no encontrado"}), 404
    return jsonify({"message": "Usuario eliminado correctamente"})
