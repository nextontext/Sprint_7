import pytest
import allure
import requests

from data import Urls, Headers


@allure.feature("Курьер")
@allure.story("Авторизация курьера")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться")
    @pytest.mark.smoke
    def test_courier_can_login(self, courier_create_with_cleanup):
        login_response = requests.post(
            Urls.LOGIN_COURIER,
            headers=Headers.JSON,
            json={
                "login": courier_create_with_cleanup["login"],
                "password": courier_create_with_cleanup["password"],
            },
        )

        assert login_response.status_code == 200
        assert "id" in login_response.json()

    @allure.title("Для авторизации нужно передать логин")
    @pytest.mark.regression
    def test_login_courier_without_login_returns_error(
        self, courier_create_with_cleanup
    ):
        requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=courier_create_with_cleanup
        )

        payload = {"password": courier_create_with_cleanup["password"]}

        login_response = requests.post(
            Urls.LOGIN_COURIER, headers=Headers.JSON, json=payload
        )

        assert login_response.status_code == 400
        assert login_response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Для авторизации нужно передать пароль")
    @pytest.mark.regression
    def test_login_courier_without_password_returns_error(
        self, courier_create_with_cleanup
    ):
        payload = {
            "login": courier_create_with_cleanup["login"],
            "password": "",
        }

        login_response = requests.post(
            Urls.LOGIN_COURIER, headers=Headers.JSON, json=payload
        )

        assert login_response.status_code == 400
        assert login_response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Нельзя авторизоваться с неправильным паролем")
    @pytest.mark.regression
    def test_login_courier_with_wrong_password_returns_error(
        self, courier_create_with_cleanup
    ):
        payload = {
            "login": courier_create_with_cleanup["login"],
            "password": courier_create_with_cleanup["password"] + "_wrong",
        }

        login_response = requests.post(
            Urls.LOGIN_COURIER, headers=Headers.JSON, json=payload
        )

        assert login_response.status_code == 404
        assert login_response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Нельзя авторизоваться под несуществующим пользователем")
    @pytest.mark.regression
    def test_login_nonexistent_courier_returns_error(self, courier_payload):
        payload = {
            "login": courier_payload["login"],
            "password": courier_payload["password"],
        }

        login_response = requests.post(
            Urls.LOGIN_COURIER, headers=Headers.JSON, json=payload
        )

        assert login_response.status_code == 404
        assert login_response.json()["message"] == "Учетная запись не найдена"
