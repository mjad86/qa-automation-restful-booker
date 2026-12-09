from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL, DEFAULT_TIMEOUT


class ReservationPage:
    # The same "Reserve Now" text is used to open the form and to submit it
    RESERVE_BUTTON = (By.XPATH, "//button[normalize-space()='Reserve Now']")
    FIRSTNAME = (By.NAME, "firstname")
    LASTNAME = (By.NAME, "lastname")
    EMAIL = (By.NAME, "email")
    PHONE = (By.NAME, "phone")
    ERROR_ALERT = (By.CSS_SELECTOR, "div.alert.alert-danger")
    CONFIRMED_TITLE = (By.XPATH, "//h2[normalize-space()='Booking Confirmed']")
    CONFIRMED_DATES = (By.CSS_SELECTOR, ".booking-card p.text-center")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def _click(self, locator):
        """Scroll the element to the centre instantly, then click it.
        If another element still covers it, fall back to a JavaScript click."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        # 'instant' overrides the site's smooth scrolling, so the click doesn't land mid-animation
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def open(self, room_id, checkin, checkout):
        # Dates go in the URL, so the test doesn't depend on the calendar widget
        self.driver.get(f"{BASE_URL}/reservation/{room_id}?checkin={checkin}&checkout={checkout}")

    def open_form(self):
        # Wait for the page to load, then open the form only if it is still hidden
        self.wait.until(EC.element_to_be_clickable(self.RESERVE_BUTTON))
        if not self.driver.find_elements(*self.FIRSTNAME):
            self._click(self.RESERVE_BUTTON)
        self.wait.until(EC.visibility_of_element_located(self.FIRSTNAME))

    def fill_guest(self, guest):
        self.driver.find_element(*self.FIRSTNAME).send_keys(guest["firstname"])
        self.driver.find_element(*self.LASTNAME).send_keys(guest["lastname"])
        self.driver.find_element(*self.EMAIL).send_keys(guest["email"])
        self.driver.find_element(*self.PHONE).send_keys(guest["phone"])

    def submit(self):
        self._click(self.RESERVE_BUTTON)

    def book(self, guest):
        self.open_form()
        self.fill_guest(guest)
        self.submit()

    def is_confirmed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.CONFIRMED_TITLE))
            return True
        except TimeoutException:
            return False

    def confirmed_dates(self):
        return self.driver.find_element(*self.CONFIRMED_DATES).text.strip()

    def error_is_shown(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.ERROR_ALERT))
            return True
        except TimeoutException:
            return False