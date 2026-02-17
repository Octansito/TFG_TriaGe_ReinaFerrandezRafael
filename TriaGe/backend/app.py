"""Archivo principal de Flask con una interfaz HTML y un endpoint de estado."""
from __future__ import annotations

from flask import Flask, jsonify, render_template

# Este bloque permite ejecutar el proyecto tanto como paquete como script suelto.
try:
    from .config import Config
    from .db import check_db_connection
except ImportError:
    from config import Config
    from db import check_db_connection

app = Flask(__name__)
app.config.from_object(Config)


@app.get("/")
def home():
    """Muestra la pagina principal con el estado actual de la base de datos."""
    db_ok, db_message = check_db_connection()
    return render_template("index.html", db_ok=db_ok, db_message=db_message)


@app.get("/health")
def health():
    """Devuelve un JSON simple con el estado del backend y de MySQL."""
    db_ok, db_message = check_db_connection()
    status_code = 200 if db_ok else 500
    return (
        jsonify(
            {
                "ok": db_ok,
                "service": "flask",
                "database": "connected" if db_ok else "disconnected",
                "message": db_message,
            }
        ),
        status_code,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
