"""Configuración leída de variables de entorno (archivo .env en local)."""
import os

from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017/Themis")
SECRETO_JWT = os.getenv("secreto")
MINUTOS_TOKEN = int(os.getenv("MINUTOS_TOKEN", "5"))
DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"
