"""Ayudas para convertir documentos de MongoDB a JSON."""
from bson import ObjectId
from bson.errors import InvalidId


def a_json(documento):
    documento = dict(documento)
    if "_id" in documento:
        documento["_id"] = str(documento["_id"])
    return documento


def id_mongo(valor):
    """Acepta un ObjectId en texto o un _id propio (por ejemplo, un número)."""
    if isinstance(valor, str):
        try:
            return ObjectId(valor)
        except InvalidId:
            return valor
    return valor
