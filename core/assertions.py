# core/assertions.py

def assert_status_code(response, expected_code):
    assert response.status_code == expected_code, \
        f"Expected {expected_code}, got {response.status_code}"


def assert_json_key(response, key):
    json_data = response.json()
    assert key in json_data, f"Key '{key}' not found in response"


def assert_json_value(response, key, expected_value):
    json_data = response.json()
    assert json_data[key] == expected_value, \
        f"Expected {expected_value}, got {json_data[key]}"

def assert_error_message(response, expected_message):
    assert response.json()["error"] == expected_message
