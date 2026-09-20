"""API Test Suite: RESTful Booker Booking CRUD Lifecycle Integration Tests."""

import pytest

from api_client.booking_client import BookingClient


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.regression
def test_complete_booking_crud_lifecycle(booking_client: BookingClient, auth_token: str, sample_booking_payload: dict):
    """End-to-End API Integration Workflow:

    Create Booking -> Read by ID -> Search by Name/Dates -> Partial Update (PATCH) ->
    Full Update (PUT) -> Delete (DELETE) -> Verify Not Found (404).
    """
    # 1. CREATE BOOKING (POST)
    create_res = booking_client.create_booking(sample_booking_payload)
    assert create_res.status == 200, f"Expected 200, got {create_res.status}"
    create_data = create_res.json()

    assert "bookingid" in create_data
    booking_id = create_data["bookingid"]
    assert create_data["booking"]["firstname"] == sample_booking_payload["firstname"]
    assert create_data["booking"]["lastname"] == sample_booking_payload["lastname"]
    assert create_data["booking"]["totalprice"] == sample_booking_payload["totalprice"]

    # 2. RETRIEVE BOOKING BY ID (GET)
    get_res = booking_client.get_booking(booking_id)
    assert get_res.status == 200
    get_data = get_res.json()
    assert get_data["firstname"] == sample_booking_payload["firstname"]
    assert get_data["additionalneeds"] == sample_booking_payload["additionalneeds"]

    # 3. QUERY BOOKINGS BY NAME (GET filter)
    filter_res = booking_client.get_bookings(
        params={"firstname": sample_booking_payload["firstname"], "lastname": sample_booking_payload["lastname"]}
    )
    assert filter_res.status == 200
    filter_data = filter_res.json()
    assert any(b.get("bookingid") == booking_id for b in filter_data)

    # 4. PARTIAL UPDATE (PATCH)
    patch_payload = {"firstname": "Abhishek-Updated", "totalprice": 1500}
    patch_res = booking_client.partial_update_booking(booking_id, patch_payload, token=auth_token)
    assert patch_res.status == 200
    patch_data = patch_res.json()
    assert patch_data["firstname"] == "Abhishek-Updated"
    assert patch_data["totalprice"] == 1500

    # 5. FULL UPDATE (PUT)
    put_payload = {
        "firstname": "Abhishek-Final",
        "lastname": "Raj-Architect",
        "totalprice": 2000,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-11-01",
            "checkout": "2026-11-15",
        },
        "additionalneeds": "VIP Suite",
    }
    put_res = booking_client.update_booking(booking_id, put_payload, token=auth_token)
    assert put_res.status == 200
    put_data = put_res.json()
    assert put_data["firstname"] == "Abhishek-Final"
    assert put_data["lastname"] == "Raj-Architect"
    assert put_data["totalprice"] == 2000
    assert put_data["depositpaid"] is False

    # 6. DELETE BOOKING (DELETE)
    delete_res = booking_client.delete_booking(booking_id, token=auth_token)
    assert delete_res.status == 201, f"Expected 201 on delete, got {delete_res.status}"

    # 7. VERIFY RECORD NO LONGER EXISTS (GET -> 404)
    verify_res = booking_client.get_booking(booking_id)
    assert verify_res.status == 404, f"Expected 404 for deleted booking, got {verify_res.status}"


@pytest.mark.api
@pytest.mark.regression
def test_unauthorized_booking_deletion_rejected(booking_client: BookingClient, sample_booking_payload: dict):
    """Verify security controls: Attempting to delete without valid token is rejected."""
    # Create a temporary booking
    create_res = booking_client.create_booking(sample_booking_payload)
    assert create_res.status == 200
    booking_id = create_res.json()["bookingid"]

    # Attempt deletion with invalid token
    bad_delete_res = booking_client.delete_booking(booking_id, token="invalid_token_12345")
    assert bad_delete_res.status == 403, f"Expected 403 Forbidden, got {bad_delete_res.status}"

    # Clean up with actual token in teardown or let test environment handle it
