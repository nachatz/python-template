from __future__ import annotations
from typing import Dict
import requests


class AuthAPI:
    def __init__(self, base_url: str) -> None:
        self._base_url = base_url

    def login(self, email: str, password: str) -> Dict[str, str]:
        response = requests.post(
            f"{self._base_url}/login",
            json={"email": email, "password": password},
            timeout=5,
        )
        response.raise_for_status()
        return response.json()