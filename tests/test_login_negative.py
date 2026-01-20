# tests/test_login_negative.py

from core.api_client import APIClient
from core.assertions import assert_status_code, assert_json_key, assert_error_message

client = APIClient()

def test_login_failure_missing_password():
    payload = {
        "email": "test@test.com"
    }

    response = client.post("/login", payload)

    assert_status_code(response, 400)
    assert_json_key(response, "error")
