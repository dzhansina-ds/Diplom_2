import pytest
import requests
from generator import Generator
from url import URL
from data import TestAnswer

@pytest.fixture
def create_user():
    payload = {
        'email': Generator().generate_random_email(),
        'password': Generator().generate_random_password(),
        'name': Generator().generate_random_name()
    }

    response = requests.post(URL.REGISTRATION, data=payload)

    access_token = response.json().get("accessToken")
    payload["accessToken"] = access_token

    yield payload

    headers = {'Authorization': access_token}
    requests.delete(URL.USER, headers=headers) 


@pytest.fixture
def ingredient_hash():
    response = requests.get(URL.INGREDIENT_HASH)
    hash = response.json()["data"][1]["_id"]

    return hash