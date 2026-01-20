# tests/test_get_user.py
from core.api_client import APIClient
from core.assertions import *

client = APIClient()

def test_get_single_user():
    response = client.get("/users/2")

    assert_status_code(response, 200)
    assert_json_key(response, "data")
    assert_json_key(response.json()["data"], "email")
