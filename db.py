import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("Falta configurar DATABASE_URL en el archivo .env")

    return psycopg2.connect(database_url, sslmode="require")
