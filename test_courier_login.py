import os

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
        login = None
        password = None

        if login_type == "valid":
            login = courier["login"]
        elif login_type == "invalid":
            login = "nonexistent_courier"

        if password_type == "valid":
            password = courier["password"]

        payload = {
            "login": login,
            "password": password,
        }

        response = requests.post(
            f"{BASE_URL}/api/v1/courier/login",
            json=payload,
        )

        assert response.status_code == expected_status

        if expected_status == 200:
            assert "id" in response.json()

        elif expected_status == 400:
            assert response.json()["message"] == (
                "Недостаточно данных для входа"
            )

        elif expected_status == 404:
            assert response.json()["message"] == (
                "Учетная запись не найдена"
            )