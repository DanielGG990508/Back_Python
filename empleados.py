"""Servicios CRUD de empleados (/Pruebas)."""
from flask import Blueprint, current_app, jsonify, request

from security import requiere_token
from utils import a_json, id_mongo

empleados = Blueprint("empleados", __name__, url_prefix="/Pruebas")


def _coleccion():
    return current_app.config["DB"].Empleado


@empleados.get("/Conection")
def get_connection():
    return "¡Hola mundo conexión!"


@empleados.post("/Insertar")
@requiere_token()
def insertar_empleado():
    data = (request.get_json(silent=True) or {}).get("data")
    if not isinstance(data, dict):
        return jsonify({"error": "Se esperaba un objeto en 'data'"}), 400
    empleado_id = _coleccion().insert_one(data).inserted_id
    return jsonify({"Empleado Insertado": str(empleado_id)}), 201


@empleados.get("/Listar")
@requiere_token()
def consulta_general():
    return jsonify({"data": [a_json(e) for e in _coleccion().find({})]})


@empleados.post("/Empleado")
@requiere_token()
def consulta_empleado():
    empleado_id = (request.get_json(silent=True) or {}).get("_id")
    empleado = _coleccion().find_one({"_id": id_mongo(empleado_id)})
    if not empleado:
        return jsonify({"message": "Empleado no encontrado"}), 404
    return jsonify({"message": "Empleado encontrado", "data": a_json(empleado)})


@empleados.put("/Editar")
@requiere_token()
def editar_empleado():
    data = dict(request.get_json(silent=True) or {})
    empleado_id = data.pop("_id", None)
    if empleado_id is None or not data:
        return jsonify({"error": "Se esperaba '_id' y al menos un campo a cambiar"}), 400
    result = _coleccion().update_one({"_id": id_mongo(empleado_id)}, {"$set": data})
    if result.matched_count == 0:
        return jsonify({"message": "Empleado no encontrado"}), 404
    return jsonify({"message": "Empleado actualizado correctamente"})


@empleados.delete("/Eliminar")
@requiere_token()
def eliminar_empleado():
    empleado_id = (request.get_json(silent=True) or {}).get("_id")
    result = _coleccion().delete_one({"_id": id_mongo(empleado_id)})
    if result.deleted_count == 0:
        return jsonify({"message": "Empleado no encontrado"}), 404
    return jsonify({"message": "Empleado eliminado correctamente"})
