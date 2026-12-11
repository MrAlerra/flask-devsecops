import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health_devuelve_200(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_index_carga(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Flask DevSecOps" in r.data


def test_ruta_inexistente_404(client):
    assert client.get("/no-existe").status_code == 404
