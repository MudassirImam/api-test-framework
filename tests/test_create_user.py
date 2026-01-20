# tests/test_create_user.py
from core.api_client import APIClient
from core.assertions import *

client = APIClient()

def test_create_user():
    payload = {
        "name": "Mudassir",
        "job": "QA Engineer"
    }

    response = client.post("/users", payload)

    assert_status_code(response, 201)
    assert_json_key(response, "id")
    assert_json_value(response, "name", "Mudassir")
