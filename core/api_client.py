# core/api_client.py
import requests
from config.config import BASE_URL, HEADERS

class APIClient:

    def get(self, endpoint, params=None):
        response = requests.get(
            url=f"{BASE_URL}{endpoint}",
            headers=HEADERS,
            params=params
        )
        return response

    def post(self, endpoint, payload):
        response = requests.post(
            url=f"{BASE_URL}{endpoint}",
            headers=HEADERS,
            json=payload
        )
        return response
