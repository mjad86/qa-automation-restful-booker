import base64
import os
from pathlib import Path

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Avoid Chrome's password pop-ups, which can block clicks and cause flaky tests
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


# Screenshot on failure: saved to screenshots/ and embedded in the HTML report
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is None:
            return

        Path("screenshots").mkdir(exist_ok=True)
        path = Path("screenshots") / f"{item.name}.png"
        drv.save_screenshot(str(path))

        html_plugin = item.config.pluginmanager.getplugin("html")
        if html_plugin:
            b64 = base64.b64encode(path.read_bytes()).decode()
            extras = getattr(report, "extras", [])
            extras.append(html_plugin.extras.image(b64, "Screenshot on failure"))
            report.extras = extras