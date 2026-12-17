import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "user": os.getenv("DB_USER", "postgres"),
    "database": os.getenv("DB_NAME", "postgres"),
    "password": os.getenv("DB_PASSWORD", "132711"),
}

SECRET_KEY = os.getenv("SECRET_KEY", "clave-secreta-paseos-colegio-2026")
APP_NAME = "Gestión de Paseos - Colegio"
DEBUG_MODE = os.getenv("DEBUG_MODE", "True") == "True"