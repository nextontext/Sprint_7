import pytest
import requests
import random
from faker import Faker

from data import Urls, Headers

fake = Faker("ru_RU")


@pytest.fixture
def courier_payload():
    return {
        "login": fake.user_name(),
        "password": fake.password(),
        "firstName": fake.name(),
    }


@pytest.fixture
def order_payload():
    return {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.address(),
        "metroStation": random.randint(1, 275),
        "phone": fake.phone_number(),
        "rentTime": random.randint(1, 24),
        "deliveryDate": fake.date_between(
            start_date="+1d", end_date="+30d"
        ).isoformat(),
        "comment": fake.text(max_nb_chars=50),
        "color": [random.choice(["BLACK", "GRAY"])],
    }


@pytest.fixture
def courier_login_with_cleanup(courier_payload):
    requests.post(Urls.CREATE_COURIER, headers=Headers.JSON, json=courier_payload)

    login_response = requests.post(
        Urls.LOGIN_COURIER,
        json={
            "login": courier_payload["login"],
            "password": courier_payload["password"],
        },
    )

    if login_response.status_code == 200:
        yield login_response

    courier_id = login_response.json()["id"]
    requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")


@pytest.fixture
def courier_payload_with_cleanup(courier_payload):
    yield courier_payload

    login_response = requests.post(
        Urls.LOGIN_COURIER,
        json={
            "login": courier_payload["login"],
            "password": courier_payload["password"],
        },
    )

    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
        requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")


@pytest.fixture
def courier_create_with_cleanup(courier_payload):
    requests.post(Urls.CREATE_COURIER, headers=Headers.JSON, json=courier_payload)

    yield courier_payload

    login_response = requests.post(
        Urls.LOGIN_COURIER,
        json={
            "login": courier_payload["login"],
            "password": courier_payload["password"],
        },
    )

    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
        requests.delete(f"{Urls.DELETE_COURIER}/{courier_id}")


@pytest.fixture
def create_order_with_cancel(order_payload):
    create_order = requests.post(Urls.ORDER, headers=Headers.JSON, json=order_payload)
    track = create_order.json()["track"]
    
    yield track

    payload = {"track": track}
    requests.put(Urls.CANCEL_ORDER, headers=Headers.JSON, json=payload)
