import pytest
import requests

from utils.helpers import leer_posts_json

BASE_URL = "https://jsonplaceholder.typicode.com"

DATOS = leer_posts_json()


@pytest.mark.parametrize("caso", [DATOS["consulta"]])
def test_obtener_post(caso):
    response = requests.get(
        f"{BASE_URL}/posts/{caso['id']}"
    )

    assert response.status_code == caso["status_esperado"]

    data = response.json()

    assert data["id"] == caso["id"]
    assert "title" in data
    assert "body" in data


def test_crear_post():
    payload = {
        "title": DATOS["creacion"]["title"],
        "body": DATOS["creacion"]["body"],
        "userId": DATOS["creacion"]["userId"]
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == DATOS["creacion"]["status_esperado"]

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert "id" in data


def test_eliminar_post():
    post_id = DATOS["eliminacion"]["id"]

    response = requests.delete(
        f"{BASE_URL}/posts/{post_id}"
    )

    assert response.status_code == DATOS["eliminacion"]["status_esperado"]
    assert response.json() == {}
