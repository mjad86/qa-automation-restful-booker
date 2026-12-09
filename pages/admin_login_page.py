from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import ADMIN_PASSWORD, ADMIN_USER, BASE_URL, DEFAULT_TIMEOUT


class AdminLoginPage:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "doLogin")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def login(self, user=ADMIN_USER, password=ADMIN_PASSWORD):
        self.driver.get(f"{BASE_URL}/admin")
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(user)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        # Logged in when the login button disappears
        self.wait.until(EC.invisibility_of_element_located(self.LOGIN_BUTTON))