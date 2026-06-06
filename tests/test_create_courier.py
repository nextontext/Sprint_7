import pytest
import allure
import requests

from data import Urls, Headers


@allure.feature("Курьер")
@allure.story("Создание курьера")
class TestCreateCourier:
    @allure.title("Курьер успешно создается")
    @pytest.mark.smoke
    def test_create_courier_success(self, courier_payload_with_cleanup):
        response = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=courier_payload_with_cleanup
        )

        assert response.status_code == 201
        assert response.json()["ok"] is True

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    @pytest.mark.regression
    def test_cannot_create_two_identical_couriers(self, courier_payload_with_cleanup):
        payload = courier_payload_with_cleanup
        courier_1 = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=payload
        )
        courier_2 = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=payload
        )

        assert courier_1.status_code == 201
        assert courier_2.status_code == 409
        assert (
            courier_2.json()["message"]
            == "Этот логин уже используется. Попробуйте другой."
        )

    @allure.title("Нельзя создать пользователя без пароля")
    @pytest.mark.regression
    def test_check_required_password_field(self, courier_payload):
        payload = courier_payload
        payload.pop("password")

        response = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=payload
        )

        assert response.status_code == 400
        assert (
            response.json()["message"]
            == "Недостаточно данных для создания учетной записи"
        )

    @allure.title("Нельзя создать пользователя без логина")
    @pytest.mark.regression
    def test_check_required_login_field(self, courier_payload):
        """Нельзя создать пользователя без передачи логина"""
        payload = courier_payload
        payload.pop("login")

        response = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=payload
        )

        assert response.status_code == 400
        assert (
            response.json()["message"]
            == "Недостаточно данных для создания учетной записи"
        )
