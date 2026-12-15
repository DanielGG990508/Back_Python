"""Generación y validación de tokens JWT."""
import datetime
from functools import wraps

import jwt
from flask import current_app, jsonify, request


def _secreto():
    secreto = current_app.config.get("SECRETO_JWT")
    if not secreto:
        raise RuntimeError("Falta la variable de entorno 'secreto' para firmar los tokens")
    return secreto


def generar_token(usuario, perfil):
    ahora = datetime.datetime.now(tz=datetime.UTC)
    payload = {
        "iat": ahora,
        "exp": ahora + datetime.timedelta(minutes=current_app.config["MINUTOS_TOKEN"]),
        "username": usuario,
        "roles": perfil,
    }
    return jwt.encode(payload, _secreto(), algorithm="HS256")


def verificar_token(headers):
    """Devuelve el payload del token si es válido, o None."""
    autorizacion = headers.get("Authorization", "")
    partes = autorizacion.split(" ")
    if len(partes) != 2 or partes[0] != "Bearer" or not partes[1]:
        return None
    try:
        return jwt.decode(partes[1], _secreto(), algorithms=["HS256"])
    except jwt.InvalidTokenError:
        return None


def requiere_token(*roles):
    """Decorador: exige un token válido y, si se indican, uno de los roles."""

    def decorador(funcion):
        @wraps(funcion)
        def envoltura(*args, **kwargs):
            payload = verificar_token(request.headers)
            if payload is None:
                return jsonify({"mensaje": "Token inválido o ausente"}), 401
            if roles and payload.get("roles") not in roles:
                return jsonify({"mensaje": "Usuario no autorizado"}), 403
            return funcion(*args, **kwargs)

        return envoltura

    return decorador
