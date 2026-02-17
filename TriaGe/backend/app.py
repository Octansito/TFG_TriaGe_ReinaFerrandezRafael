"""Archivo principal de Flask con una interfaz HTML y endpoints de API."""
from __future__ import annotations

from contextlib import closing

from flask import Flask, jsonify, render_template, request

# Este bloque permite ejecutar el proyecto tanto como paquete como script suelto.
try:
    from .config import Config
    from .db import check_db_connection, get_db_connection
except ImportError:
    from config import Config
    from db import check_db_connection, get_db_connection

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


@app.get("/api/usuarios")
def listar_usuarios():
    """Devuelve la lista de usuarios ordenada por id descendente."""
    try:
        with closing(get_db_connection()) as connection:
            with closing(connection.cursor(dictionary=True)) as cursor:
                cursor.execute(
                    """
                    SELECT
                        id_usuario,
                        dni,
                        nombre,
                        email,
                        telefono,
                        direccion,
                        fecha_alta,
                        rol,
                        activo,
                        created_at,
                        updated_at
                    FROM usuario
                    ORDER BY id_usuario DESC
                    """
                )
                usuarios = cursor.fetchall()

        return jsonify({"ok": True, "data": usuarios}), 200
    except Exception as error:
        return jsonify({"ok": False, "message": f"Error al listar usuarios: {error}"}), 500


@app.post("/api/usuarios")
def crear_usuario():
    """Crea un usuario nuevo con validacion basica de campos obligatorios."""
    datos = request.get_json(silent=True) or {}

    # Campos obligatorios.
    dni = (datos.get("dni") or "").strip()
    nombre = (datos.get("nombre") or "").strip()
    email = (datos.get("email") or "").strip()

    if not dni or not nombre or not email:
        return (
            jsonify(
                {
                    "ok": False,
                    "message": "Faltan campos obligatorios: dni, nombre, email",
                }
            ),
            400,
        )

    # Campos opcionales con valores por defecto simples.
    telefono = (datos.get("telefono") or "").strip() or None
    direccion = (datos.get("direccion") or "").strip() or None
    fecha_alta = datos.get("fecha_alta")
    rol = datos.get("rol") or "Voluntario"
    password_hash = datos.get("password_hash")
    activo = 1 if datos.get("activo", True) else 0

    if rol not in {"Responsable", "Voluntario"}:
        return jsonify({"ok": False, "message": "Rol invalido"}), 400

    try:
        with closing(get_db_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(
                    """
                    INSERT INTO usuario (
                        dni,
                        nombre,
                        email,
                        telefono,
                        direccion,
                        fecha_alta,
                        rol,
                        password_hash,
                        activo
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        dni,
                        nombre,
                        email,
                        telefono,
                        direccion,
                        fecha_alta,
                        rol,
                        password_hash,
                        activo,
                    ),
                )
                connection.commit()
                nuevo_id = cursor.lastrowid

        return jsonify({"ok": True, "id_usuario": nuevo_id}), 201
    except Exception as error:
        mensaje = str(error)
        if "Duplicate entry" in mensaje:
            return jsonify({"ok": False, "message": "DNI o email ya existe"}), 409
        return jsonify({"ok": False, "message": f"Error al crear usuario: {mensaje}"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
