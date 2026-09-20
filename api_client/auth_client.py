"""Authentication client for RESTful Booker API."""

from typing import Optional

from playwright.sync_api import APIRequestContext

from api_client.base_api_client import BaseAPIClient
from config import Config


class AuthClient(BaseAPIClient):
    """Client for authentication endpoints."""

    def __init__(self, request_context: APIRequestContext, base_url: Optional[str] = None):
        target_url = base_url or Config.API_BASE_URL
        super().__init__(request_context, target_url)

    def create_token(self, username: Optional[str] = None, password: Optional[str] = None) -> str:
        """Generate an auth token for admin operations."""
        payload = {
            "username": username or Config.API_USERNAME,
            "password": password or Config.API_PASSWORD,
        }
        response = self.post("/auth", data=payload)
        if response.status != 200:
            raise RuntimeError(f"Auth token generation failed with status {response.status}: {response.text()}")

        data = response.json()
        token = data.get("token")
        if not token:
            raise RuntimeError(f"Token not returned in auth response: {data}")
        return token
