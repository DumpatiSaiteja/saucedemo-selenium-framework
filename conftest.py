import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.test_data import PASSWORD, STANDARD_USER


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", default=False,
                     help="Run Chrome with a visible window (default is headless)")


@pytest.fixture
def driver(request):
    options = Options()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    drv = webdriver.Chrome(options=options)  # Selenium Manager fetches the driver
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory(driver, login_page):
    """A browser already logged in as the standard user, on the products page."""
    login_page.login(STANDARD_USER, PASSWORD)
    page = InventoryPage(driver)
    assert page.title() == "Products"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On failure, save a screenshot and embed it in the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            os.makedirs("reports/screenshots", exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            drv.save_screenshot(f"reports/screenshots/{item.name}_{stamp}.png")
            try:
                import pytest_html
                extras = getattr(report, "extras", [])
                extras.append(pytest_html.extras.png(drv.get_screenshot_as_base64()))
                report.extras = extras
            except Exception:
                pass
