import pytest

from pages.inventory_page import InventoryPage
from utils.test_data import LOCKED_OUT_USER, PASSWORD, STANDARD_USER


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login(driver, login_page):
    login_page.login(STANDARD_USER, PASSWORD)
    assert InventoryPage(driver).title() == "Products"


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", [
    (LOCKED_OUT_USER, PASSWORD, "Sorry, this user has been locked out."),
    (STANDARD_USER, "wrong_password", "Username and password do not match"),
    ("", PASSWORD, "Username is required"),
    (STANDARD_USER, "", "Password is required"),
], ids=["locked_out_user", "wrong_password", "empty_username", "empty_password"])
def test_invalid_login(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.error_message()


@pytest.mark.regression
def test_logout(driver, inventory):
    inventory.logout()
    assert driver.current_url.rstrip("/") == "https://www.saucedemo.com"
