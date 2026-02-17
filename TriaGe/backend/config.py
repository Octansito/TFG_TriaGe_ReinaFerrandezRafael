"""Configuracion de la aplicacion usando variables de entorno."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# Carga el archivo .env del backend aunque ejecutes comandos desde otra carpeta.
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Guarda en un solo sitio la configuracion que usa Flask."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_NAME = os.getenv("DB_NAME", "triage")
    DB_USER = os.getenv("DB_USER", "triage_user")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "triage_pass")
