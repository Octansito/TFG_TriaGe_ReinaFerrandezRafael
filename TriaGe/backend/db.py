"""Funciones de apoyo para abrir y validar conexiones a MySQL."""
from __future__ import annotations

from contextlib import closing

import mysql.connector
from mysql.connector import Error

# Este bloque permite importar config de forma estable en distintos modos de ejecucion.
try:
    from .config import Config
except ImportError:
    from config import Config


def get_db_connection() -> mysql.connector.MySQLConnection:
    """Abre y devuelve una conexion nueva a MySQL con la configuracion actual."""
    return mysql.connector.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME,
    )


def check_db_connection() -> tuple[bool, str]:
    """Comprueba si MySQL responde y devuelve estado mas mensaje."""
    try:
        with closing(get_db_connection()) as connection:
            if connection.is_connected():
                return True, "Conexion con MySQL correcta"
            return False, "MySQL no responde"
    except Error as error:
        return False, f"Error MySQL: {error}"
