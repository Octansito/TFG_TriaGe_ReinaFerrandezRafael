# TriaGe - Base Flask + MySQL

Proyecto inicial para aprender con una arquitectura simple:
- Backend: Flask (Python)
- Frontend: HTML + CSS (templates de Flask)
- Base de datos: MySQL en Docker

## 1) Levantar MySQL (Docker)

```powershell
cd docker
docker compose up -d
```

MySQL quedara expuesto en `localhost:3307`.

## 2) Preparar backend Flask

```powershell
cd ..\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## 3) Ejecutar aplicacion

```powershell
flask run
```

Abrir en navegador: `http://127.0.0.1:5000`

## 4) Endpoint de salud

`GET http://127.0.0.1:5000/health`

Devuelve JSON con estado de Flask y de la conexion MySQL.
