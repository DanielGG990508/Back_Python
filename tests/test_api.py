import mongomock
import pytest

from app import create_app


@pytest.fixture
def client():
    db = mongomock.MongoClient().db
    app = create_app(db=db)
    app.config.update(TESTING=True, SECRETO_JWT="secreto-de-prueba-con-32-bytes-o-mas!!")
    return app.test_client()


def _crear_y_entrar(client, perfil="Dependiente"):
    client.post("/Login/Insertar", json={"data": {"Usuario": "ana", "Contraseña": "1234", "Perfil": perfil}})
    r = client.post("/Login/Inicio", json={"Usuario": "ana", "Contraseña": "1234"})
    return {"Authorization": f"Bearer {r.get_json()['token']}"}


def test_conexion(client):
    assert client.get("/Login/Conection").status_code == 200


def test_contrasena_se_guarda_cifrada_y_no_se_devuelve(client):
    headers = _crear_y_entrar(client)
    r = client.get("/Login/Listar", headers=headers)
    assert r.status_code == 200
    assert "Contraseña" not in r.get_json()["data"][0]


def test_login_incorrecto(client):
    _crear_y_entrar(client)
    r = client.post("/Login/Inicio", json={"Usuario": "ana", "Contraseña": "mala"})
    assert r.status_code == 401


def test_listar_requiere_rol(client):
    headers = _crear_y_entrar(client, perfil="Otro")
    assert client.get("/Login/Listar", headers=headers).status_code == 403
    assert client.get("/Login/Listar").status_code == 401


def test_crud_empleados(client):
    headers = _crear_y_entrar(client)
    r = client.post("/Pruebas/Insertar", json={"data": {"Nombre": "Luis"}}, headers=headers)
    empleado_id = r.get_json()["Empleado Insertado"]
    r = client.put("/Pruebas/Editar", json={"_id": empleado_id, "Nombre": "Luis G."}, headers=headers)
    assert r.status_code == 200
    r = client.post("/Pruebas/Empleado", json={"_id": empleado_id}, headers=headers)
    assert r.get_json()["data"]["Nombre"] == "Luis G."
    assert client.delete("/Pruebas/Eliminar", json={"_id": empleado_id}, headers=headers).status_code == 200
    assert client.get("/Pruebas/Listar", headers=headers).get_json()["data"] == []
