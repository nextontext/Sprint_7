import pytest
import allure
import requests

from data import Urls, Headers


@allure.feature("Курьер")
@allure.story("Удаление курьера")
class TestDeleteCourier:
    @allure.title("Курьер успешно удаляется")
    @pytest.mark.smoke
    def test_delete_courier_success(self, courier_payload):
        response = requests.post(
            Urls.CREATE_COURIER, headers=Headers.JSON, json=courier_payload
        )

        assert response.status_code == 201

        login_response = requests.post(
            Urls.LOGIN_COURIER,
            json={
                "login": courier_payload["login"],
                "password": courier_payload["password"],
            },
        )

        courier_id = login_response.json()["id"]
        delete_user = requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")

        assert delete_user.status_code == 200
        assert delete_user.json()["ok"] is True
