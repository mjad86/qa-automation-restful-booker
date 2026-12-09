import pytest

from pages.admin_login_page import AdminLoginPage
from pages.admin_room_page import AdminRoomPage
from pages.reservation_page import ReservationPage
from utils.test_data import random_stay, unique_guest

# Room 101 (Single). The site restores it on every data reset.
ROOM_ID = 1


def test_guest_booking_is_visible_in_admin(driver):
    """2B-04: a guest books a room, and the hotel sees the booking with the same data."""
    guest = unique_guest()
    checkin, checkout = random_stay()

    reservation = ReservationPage(driver)
    reservation.open(ROOM_ID, checkin, checkout)
    reservation.book(guest)

    assert reservation.is_confirmed(), "Booking confirmation was not shown"
    assert reservation.confirmed_dates() == f"{checkin} - {checkout}"

    AdminLoginPage(driver).login()
    room = AdminRoomPage(driver)
    room.open(ROOM_ID)
    booking = room.find_booking(guest["lastname"])

    assert booking["firstname"] == guest["firstname"]
    assert booking["checkin"] == checkin
    assert booking["checkout"] == checkout


@pytest.mark.xfail(
    raises=AssertionError,
    strict=True,
    reason="Known defect 2B-02: booking taken dates shows 'This page couldn't load' "
           "instead of an availability message",
)
def test_booking_taken_dates_shows_unavailable_message(driver):
    """2B-02: booking dates that are already taken should show a clear error."""
    checkin, checkout = random_stay()
    reservation = ReservationPage(driver)

    # Precondition: our own first booking for these dates
    reservation.open(ROOM_ID, checkin, checkout)
    reservation.book(unique_guest())
    if not reservation.is_confirmed():
        pytest.fail("Precondition failed: the first booking was not confirmed")

    # Same dates again
    reservation.open(ROOM_ID, checkin, checkout)
    reservation.book(unique_guest())

    assert reservation.error_is_shown(), "Expected an 'unavailable dates' message"