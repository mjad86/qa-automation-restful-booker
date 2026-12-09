from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL, DEFAULT_TIMEOUT


class AdminRoomPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def open(self, room_id):
        self.driver.get(f"{BASE_URL}/admin/room/{room_id}")

    def find_booking(self, lastname):
        # Each booking is a div.detail row; we find the one with our unique last name
        row_locator = (
            By.XPATH,
            f"//div[contains(@class,'detail')][.//div[normalize-space()='{lastname}']]",
        )
        row = self.wait.until(EC.visibility_of_element_located(row_locator))
        cells = [c.text.strip() for c in row.find_elements(By.CSS_SELECTOR, "div.row > div")]
        # Column order on the page: first name, last name, price, deposit, check-in, check-out
        return {
            "firstname": cells[0],
            "lastname": cells[1],
            "price": cells[2],
            "deposit": cells[3],
            "checkin": cells[4],
            "checkout": cells[5],
        }