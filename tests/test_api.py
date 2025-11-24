import json

import pytest
import requests
from app.models.User import User

@pytest.fixture(scope="module")
def fill_db():
    with open("../app/users.json") as f:
        users = json.load(f)
    api_users = []
    for user in users:
        response = requests.post("http://localhost:8000/api/users/", json=user)
        api_users.append(response.json())
    user_ids = [user["id"] for user in api_users]
    yield user_ids
    for user_id in user_ids:
        requests.delete(f"http://localhost:8000/api/users/{user_id}")

@pytest.fixture
def all_users(app_url):
    response = requests.get(app_url + "/api/users/")
    assert response.status_code == 200
    users = response.json()
    return users

def test_no_duplicate_users(all_users):
    users_ids = [user["id"] for user in all_users]
    assert len(users_ids) == len(set(users_ids))

def test_users(app_url):
    response = requests.get(app_url + "/api/users/")
    assert response.status_code == 200
    users = response.json()
    for user in users:
        assert User.model_validate(user)


def test_user(app_url, fill_db):
    for user_id in (fill_db[0], fill_db[-1]):
        response = requests.get(f"{app_url}/api/users/{user_id}")
        assert response.status_code == 200
        user = response.json()
        assert User.model_validate(user)

@pytest.mark.parametrize("user_id", [15])
def test_user_non_existing_id(app_url, user_id):
    response = requests.get(f"{app_url}/api/users/{user_id}")
    assert response.status_code == 404

@pytest.mark.parametrize("user_id", ["id", 0])
def test_user_invalid_id(app_url, user_id):
    response = requests.get(f"{app_url}/api/users/{user_id}")
    assert response.status_code == 422

