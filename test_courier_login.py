
import os
import uuid

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


class TestCourierLogin:

    @pytest.mark.parametrize(
        "login_type, password_type, expected_status",
        [
            ("valid", "valid", 200),
            ("missing", "valid", 400),
            ("valid", "missing", 400),
            ("invalid", "valid", 404),
        ],
    )
    def test_courier_login(
        self,
        courier,
        login_type,
        password_type,
        expected_status,
    ):
        # Подготавливаем данные для авторизации
        payload = {}

        if login_type == "valid":
            payload["login"] = courier["login"]
        elif login_type == "invalid":
            payload["login"] = f"invalid_{uuid.uuid4().hex[:8]}"

        if password_type == "valid":
            payload["password"] = courier["password"]

        # Отправляем запрос авторизации
        response = requests.post(
            f"{BASE_URL}/api/v1/courier/login",
            json=payload,
            timeout=15,
        )

        # Проверяем статус-код
        assert response.status_code == expected_status, (
            f"Ожидался статус {expected_status}, "
            f"получен {response.status_code}. "
            f"Ответ: {response.text}"
        )

        # Проверяем тело ответа
        response_data = response.json()

        if expected_status == 200:
            assert "id" in response_data
            assert response_data["id"] == courier["id"]

        elif expected_status == 400:
            assert response_data["message"] == (
                "Недостаточно данных для входа"
            )

        elif expected_status == 404:
            assert response_data["message"] == (
                "Учетная запись не найдена"
            )

