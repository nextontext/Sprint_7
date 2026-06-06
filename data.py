class Urls:
    """URL для работы с API"""

    BASE_URL = "https://qa-scooter.education-services.ru"
    ORDER = f"{BASE_URL}/api/v1/orders"
    CANCEL_ORDER = f"{BASE_URL}/api/v1/orders/cancel"
    CREATE_COURIER = f"{BASE_URL}/api/v1/courier"
    LOGIN_COURIER = f"{BASE_URL}/api/v1/courier/login"
    DELETE_COURIER = f"{BASE_URL}/api/v1/courier"


class OrderUrls(Urls):
    """URL для получения списка заказов"""

    @staticmethod
    def order_with_path(query_params: dict = None):
        if query_params is None:
            return OrderUrls.ORDER

        params = []

        for key, value in query_params.items():
            params.append(f"{key}={value}")

        return f"{OrderUrls.ORDER}?{'&'.join(params)}"


class Headers:
    """Заголовки используемые в API-запросах"""

    JSON = {"Content-Type": "application/json"}
