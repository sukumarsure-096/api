import requests

BASE_URL = "https://jsonplaceholder.typicode.com/"

def test_get_single_user():
    # 1. Send the GET request
    response = requests.get(f"{BASE_URL}/users/1")

    # 2. Verify the HTTP status code
    assert response.status_code == 200

    # 3. Parse JSON and verify specific data
    data = response.json()
    assert data["id"] == 1
    assert "email" in data

def test_create_post():
    payload = {
        "title": "API Testing with Python",
        "body": "Learning requests and pytest",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)

    assert response.status_code == 201
    assert response.json()["title"] == payload["title"]
