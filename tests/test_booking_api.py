import pytest
import requests

from config import BASE_URL, DEFAULT_TIMEOUT
from utils.test_data import random_stay, unique_guest

BOOKING_URL = f"{BASE_URL}/ui-api/booking"
ROOM_ID = 1
# The brief warns that some script clients may be blocked by the site's firewall,
# so we send a normal browser-like User-Agent.
HEADERS = {"User-Agent": "Mozilla/5.0 (QA assessment tests)"}


def build_booking(**overrides):
    """A valid booking body with unique data. Any field can be overridden per test."""
    guest = unique_guest()
    checkin, checkout = random_stay()
    payload = {
        "roomid": ROOM_ID,
        "firstname": guest["firstname"],
        "lastname": guest["lastname"],
        "depositpaid": False,
        "email": guest["email"],
        "phone": guest["phone"],
        "bookingdates": {"checkin": checkin, "checkout": checkout},
    }
    payload.update(overrides)
    return payload


def post_booking(payload):
    return requests.post(BOOKING_URL, json=payload, headers=HEADERS, timeout=DEFAULT_TIMEOUT)


def test_api_valid_booking_is_created():
    payload = build_booking()
    response = post_booking(payload)

    assert response.status_code == 201, response.text
    body = response.json()
    assert "bookingid" in body
    assert body["lastname"] == payload["lastname"]
    assert body["bookingdates"] == payload["bookingdates"]


def test_api_rejects_phone_that_is_too_short():
    response = post_booking(build_booking(phone="12345"))
    assert response.status_code == 400, response.text


@pytest.mark.xfail(
    raises=AssertionError,
    strict=True,
    reason="Known defect 2B-01: the API accepts a phone made only of letters",
)
def test_api_rejects_phone_with_letters():
    # 12 characters: valid length, so only the content (letters) is wrong
    response = post_booking(build_booking(phone="abcdefghijkl"))
    assert response.status_code == 400, response.text