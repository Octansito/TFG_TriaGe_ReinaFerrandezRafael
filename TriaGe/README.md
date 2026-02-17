# TriaGe - Base Flask + MySQL

Proyecto inicial para aprender con una arquitectura simple:

- Backend: Flask (Python)
- Frontend: HTML + CSS (templates de Flask)
- Base de datos: MySQL en Docker

1. Levantar MySQL (Docker)

cd docker
docker compose up -d

![alt text](image-1.png)

2. Preparar backend Flask y ejecutar app

cd server
flask run

![alt text](image-2.png)

Abrir en navegador: "http://127.0.0.1:5000"
![alt text](image-3.png)

3. Endpoint de salud

Abrir en navegador: "http://127.0.0.1:5000/health"
Devuelve JSON con estado de Flask y de la conexion MySQL.

Captura de prueba:
![alt text](image.png)

Pruebas de Conexión adicionales:

Select usuarios:

Cargar en el navegador: "http://127.0.0.1:5000/api/usuarios"
![alt text](image-4.png)

Post usuario:

![alt text](image-5.png)

Cargar en el navegador: "http://127.0.0.1:5000/api/usuarios"
![alt text](image-6.png)
