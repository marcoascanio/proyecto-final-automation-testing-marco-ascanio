import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


def test_crear_post():
    payload = {
        "title": "Prueba QA Automation",
        "body": "Test de creación de un post",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert "id" in data


def test_eliminar_post():
    response = requests.delete(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert response.json() == {}