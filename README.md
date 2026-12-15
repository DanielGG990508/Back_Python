# Back_Python · API Themis

API en Flask con MongoDB para gestionar usuarios (con inicio de sesión por JWT) y empleados.

## Requisitos

- Python 3.12 o más reciente
- MongoDB en local (o la URL de un clúster en `MONGO_URI`)

## Puesta en marcha

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Llena 'secreto' con una cadena aleatoria larga
python app.py
```

La API queda en `http://127.0.0.1:5000`.

## Servicios

| Método | Ruta | Token | Descripción |
|---|---|---|---|
| POST | `/Login/Insertar` | No | Crea un usuario: `{"data": {"Usuario", "Contraseña", "Perfil"}}` |
| POST | `/Login/Inicio` | No | Inicia sesión: `{"Usuario", "Contraseña"}` y devuelve `token` |
| GET | `/Login/Listar` | Perfil `Dependiente` | Lista usuarios (sin contraseñas) |
| POST | `/Login/Usuario` | Sí | Consulta un usuario por `_id` |
| PUT | `/Login/Editar` | Sí | Edita un usuario: `{"_id", ...campos}` |
| DELETE | `/Login/Eliminar` | Sí | Elimina un usuario por `_id` |
| POST | `/Pruebas/Insertar` | Sí | Crea un empleado: `{"data": {...}}` |
| GET | `/Pruebas/Listar` | Sí | Lista empleados |
| POST | `/Pruebas/Empleado` | Sí | Consulta un empleado por `_id` |
| PUT | `/Pruebas/Editar` | Sí | Edita un empleado: `{"_id", ...campos}` |
| DELETE | `/Pruebas/Eliminar` | Sí | Elimina un empleado por `_id` |

El token se envía en el encabezado `Authorization: Bearer <token>`.

## Pruebas

```bash
pip install -r requirements-dev.txt
ruff check .
python -m pytest
```

Las pruebas usan `mongomock`, así que no necesitan MongoDB. GitHub Actions las corre en cada push y pull request.

## Seguridad

- Las contraseñas se guardan con hash (`werkzeug.security`) y nunca se devuelven.
- Los secretos viven solo en `.env` (ignorado por git) o en GitHub Secrets.
- Para generar llaves RSA nuevas: `python generar_llaves_rsa.py`.
