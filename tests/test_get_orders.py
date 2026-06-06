import pytest
import allure
import requests

from data import OrderUrls, Headers


@allure.feature("Заказы")
@allure.story("Получение списка заказов")
class TestGetOrders:
    @allure.title("Получение списка заказов курьера")
    @pytest.mark.smoke
    def test_get_courier_orders(self, courier_login_with_cleanup):
        courier_id = courier_login_with_cleanup.json()["id"]
        query_params = {"courierId": courier_id}
        response = requests.get(
            OrderUrls.order_with_path(query_params), headers=Headers.JSON
        )

        assert response.status_code == 200
        assert "orders" in response.json()

    @allure.title(
        "Получение заказов курьера возле станций Бульвар Рокоссовского и Черкизовская"
    )
    @pytest.mark.regression
    def test_get_courier_orders_by_nearest_stations(self, courier_login_with_cleanup):
        courier_id = courier_login_with_cleanup.json()["id"]
        query_params = {"courierId": courier_id, "nearestStation": '["1", "2"]'}

        response = requests.get(
            OrderUrls.order_with_path(query_params), headers=Headers.JSON
        )

        assert response.status_code == 200
        assert "orders" in response.json()

    @allure.title("Получение 10 заказов, доступных для взятия курьером")
    @pytest.mark.smoke
    def test_get_available_orders_with_limit(self):
        query_params = {"limit": 10, "page": 0}

        response = requests.get(
            OrderUrls.order_with_path(query_params), headers=Headers.JSON
        )

        assert response.status_code == 200
        assert "orders" in response.json()
        assert len(response.json()["orders"]) <= 10

    @allure.title("Получение 10 заказов возле метро Калужская")
    @pytest.mark.regression
    def test_get_available_orders_near_kaluzhskaya_station(self):
        query_params = {"limit": 10, "page": 0, "nearestStation": '["110"]'}

        response = requests.get(
            OrderUrls.order_with_path(query_params), headers=Headers.JSON
        )

        assert response.status_code == 200
        assert "orders" in response.json()
        assert len(response.json()["orders"]) <= 10
