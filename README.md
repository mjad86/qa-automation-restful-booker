# QA Automation — Restful Booker Platform

![Tests](https://github.com/mjad86/qa-automation-restful-booker/actions/workflows/tests.yml/badge.svg)

Automated tests for the public practice site https://automationintesting.online,
written for the SupportLabs × Cuez QA assessment (Part 3, target B).

## Approach
I automated the two booking scenarios I explored manually in Part 2B, at two levels:
- **UI (Selenium + Pytest, Page Object Model):** a guest books a room and the booking
  appears in the admin area with the same data; booking dates that are already taken.
- **API (requests):** the same booking rule checked directly against `POST /ui-api/booking`
  (valid booking, phone too short, phone with letters). API tests run in about 2 seconds.

I used **Python + Pytest + Selenium** because it is the stack I know well and use in my
portfolio; the brief allows any language.

**Not automated:** the contact form, calendar date picking and visual checks. They add
less value per test, and the calendar is the most fragile part of the UI to automate.

## Known defects (expected failures)
Two tests document real defects and are marked `xfail(strict=True)`:
- `test_booking_taken_dates_shows_unavailable_message` — **2B-02:** booking taken dates
  shows "This page couldn't load" instead of an availability message.
- `test_api_rejects_phone_with_letters` — **2B-01:** the API accepts a phone made only of letters.

With `strict=True`, if a defect is fixed the test passes and the run is flagged,
so the marker can be removed.

## Requirements
- Python 3.10+ (tested with 3.12 in CI and 3.15 locally)
- Google Chrome (Selenium Manager downloads the matching driver automatically)

## Install and run
```
pip install -r requirements.txt
pytest
```
On Windows, use `py -m pip install -r requirements.txt` and `py -m pytest`.
Headless mode: set `HEADLESS=1` before running.
The HTML report is generated in `reports/report.html`.
A report from a full run is committed in `report/`.

## Public, shared site
- **Own data:** every test creates its own booking with a unique last name and random
  dates 200–600 days ahead, so tests run alone, in any order, and don't clash with other users.
- **Slow site:** explicit waits up to 15 s (UI) and a 15 s timeout (API), no fixed sleeps.
- **Down site or data reset mid-test** (about every 10 minutes): the test fails with a clear
  timeout and a screenshot in the report; rerun it. I don't use automatic retries, so real
  flakiness is not hidden.
- **Click fallback:** if another element covers a button, the click falls back to JavaScript.

## CI
GitHub Actions runs all tests headless on every push and pull request, and uploads the
HTML report as an artifact (also when tests fail).

## With more time
- Contact form and admin message tests; more date edge cases (checkout before check-in, past dates).
- Clean up test bookings through the API after each run.
- Cross-browser runs (Firefox, Edge) in CI.
