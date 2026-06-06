import pytest
import allure
import requests

from data import Urls, Headers


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestOrder:
    @allure.title("Создание заказа с разными цветами самоката")
    @pytest.mark.parametrize("color", [["BLACK"], ["GRAY"], []])
    def test_create_order_with_different_colors(
        self, courier_login_with_cleanup, order_payload, color
    ):
        order_payload["color"] = color

        create_order = requests.post(
            Urls.ORDER, headers=Headers.JSON, json=order_payload
        )

        assert create_order.status_code == 201
        assert "track" in create_order.json()
