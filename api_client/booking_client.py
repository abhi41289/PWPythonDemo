"""Domain client for RESTful Booker Booking operations."""

from typing import Any, Dict, Optional

from playwright.sync_api import APIRequestContext, APIResponse

from api_client.base_api_client import BaseAPIClient
from config import Config


class BookingClient(BaseAPIClient):
    """Encapsulates all RESTful Booker /booking endpoints."""

    def __init__(self, request_context: APIRequestContext, base_url: Optional[str] = None):
        target_url = base_url or Config.API_BASE_URL
        super().__init__(request_context, target_url)

    def create_booking(self, booking_data: Dict[str, Any]) -> APIResponse:
        """Create a new booking record."""
        return self.post("/booking", data=booking_data)

    def get_booking(self, booking_id: int) -> APIResponse:
        """Retrieve a specific booking by ID."""
        return self.get(f"/booking/{booking_id}")

    def get_bookings(self, params: Optional[Dict[str, Any]] = None) -> APIResponse:
        """Filter bookings by query parameters (e.g. firstname, lastname, checkin)."""
        return self.get("/booking", params=params)

    def update_booking(self, booking_id: int, booking_data: Dict[str, Any], token: str) -> APIResponse:
        """Fully update a booking record using PUT."""
        headers = {
            "Cookie": f"token={token}",
            "Accept": "application/json",
        }
        return self.put(f"/booking/{booking_id}", data=booking_data, headers=headers)

    def partial_update_booking(self, booking_id: int, partial_data: Dict[str, Any], token: str) -> APIResponse:
        """Partially update a booking record using PATCH."""
        headers = {
            "Cookie": f"token={token}",
            "Accept": "application/json",
        }
        return self.patch(f"/booking/{booking_id}", data=partial_data, headers=headers)

    def delete_booking(self, booking_id: int, token: str) -> APIResponse:
        """Delete a booking record using DELETE."""
        headers = {
            "Cookie": f"token={token}",
        }
        return self.delete(f"/booking/{booking_id}", headers=headers)
