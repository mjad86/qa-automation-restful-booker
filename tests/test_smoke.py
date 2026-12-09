from config import BASE_URL


def test_home_page_loads(driver):
    driver.get(BASE_URL)
    assert "Restful-booker-platform" in driver.title or "Shady Meadows" in driver.page_source