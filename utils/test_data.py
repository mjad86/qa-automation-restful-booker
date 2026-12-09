import random
import time
from datetime import date, timedelta


def unique_guest():
    """Fictitious guest data. The timestamp makes the last name unique per run."""
    stamp = str(int(time.time()))[-6:]  # last 6 digits of the current time
    return {
        "firstname": "Test",
        "lastname": f"QA{stamp}",
        "email": f"qa{stamp}@example.com",
        "phone": "07700900123",  # UK range reserved for fictitious numbers
    }


def random_stay(nights=2):
    """Random future dates, far ahead, to avoid clashing with other users' bookings."""
    offset = random.randint(200, 600)  # days from today
    checkin = date.today() + timedelta(days=offset)
    checkout = checkin + timedelta(days=nights)
    return checkin.isoformat(), checkout.isoformat()  # format YYYY-MM-DD