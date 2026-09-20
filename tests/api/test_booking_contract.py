"""API Test Suite: JSON Schema & HTTP Contract Validation."""

import json
from pathlib import Path

import pytest
from jsonschema import ValidationError, validate

from api_client.booking_client import BookingClient


@pytest.fixture(scope="module")
def booking_json_schema() -> dict:
    """Load the JSON schema definition for booking responses."""
    schema_path = Path("testdata/api_schemas/booking_schema.json")
    with schema_path.open("r", encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.api
@pytest.mark.contract
@pytest.mark.regression
def test_create_booking_matches_json_schema(
    booking_client: BookingClient, sample_booking_payload: dict, booking_json_schema: dict
):
    """Verify that the Create Booking API response adheres strictly to the JSON Schema contract."""
    response = booking_client.create_booking(sample_booking_payload)
    assert response.status == 200

    response_json = response.json()

    try:
        validate(instance=response_json, schema=booking_json_schema)
    except ValidationError as err:
        pytest.fail(f"JSON Schema validation failed: {err.message}")


@pytest.mark.api
@pytest.mark.contract
@pytest.mark.regression
def test_booking_response_headers_and_content_type(booking_client: BookingClient, sample_booking_payload: dict):
    """Verify API HTTP response headers, content type, and server integrity."""
    response = booking_client.create_booking(sample_booking_payload)
    assert response.status == 200

    headers = response.headers
    assert "application/json" in headers.get("content-type", "").lower()
    assert "date" in headers
