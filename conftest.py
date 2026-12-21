
import os
import uuid

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


@pytest.fixture
def courier():
    # Генерируем уникальный логин курьера
    login = f"courier_{uuid.uuid4().hex[:8]}"

    courier_data = {
        "login": login,
        "password": "1234",
        "firstName": "Test",
    }

    # Создаём курьера
    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=courier_data,
        timeout=15,
    )

    assert response.status_code == 201, (
        f"Не удалось создать курьера: {response.text}"
    )

    # Авторизуемся и получаем ID курьера
    login_response = requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": courier_data["login"],
            "password": courier_data["password"],
        },
        timeout=15,
    )

    assert login_response.status_code == 200, (
        f"Не удалось авторизовать курьера: {login_response.text}"
    )

    courier_id = login_response.json()["id"]

    # Передаём данные в тест
    yield {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "id": courier_id,
    }

    # Удаляем курьера после завершения теста
    delete_response = requests.delete(
        f"{BASE_URL}/api/v1/courier/{courier_id}",
        timeout=15,
    )

    assert delete_response.status_code == 200, (
        f"Не удалось удалить курьера: {delete_response.text}"
    )

