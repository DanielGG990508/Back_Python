"""Punto de entrada de la API Themis."""
from flask import Flask
from pymongo import MongoClient

import config
from empleados import empleados
from usuarios import usuarios


def create_app(db=None):
    app = Flask(__name__)
    app.config["SECRETO_JWT"] = config.SECRETO_JWT
    app.config["MINUTOS_TOKEN"] = config.MINUTOS_TOKEN
    if db is None:
        db = MongoClient(config.MONGO_URI).get_default_database()
    app.config["DB"] = db
    app.register_blueprint(usuarios)
    app.register_blueprint(empleados)
    return app


if __name__ == "__main__":
    create_app().run(debug=config.DEBUG)
