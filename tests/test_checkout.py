import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.test_data import BACKPACK, CHECKOUT_INFO


def go_to_checkout(driver, inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)


@pytest.mark.smoke
@pytest.mark.regression
def test_complete_checkout_flow(driver, inventory):
    checkout = go_to_checkout(driver, inventory)
    checkout.fill_info(CHECKOUT_INFO["first"], CHECKOUT_INFO["last"], CHECKOUT_INFO["zip"])
    checkout.finish()
    assert checkout.confirmation_text() == "Thank you for your order!"


@pytest.mark.regression
@pytest.mark.parametrize("first, last, postal, expected_error", [
    ("", "Teja", "500001", "First Name is required"),
    ("Sai", "", "500001", "Last Name is required"),
    ("Sai", "Teja", "", "Postal Code is required"),
], ids=["missing_first_name", "missing_last_name", "missing_postal_code"])
def test_checkout_requires_all_fields(driver, inventory, first, last, postal, expected_error):
    checkout = go_to_checkout(driver, inventory)
    checkout.fill_info(first, last, postal)
    assert expected_error in checkout.error_message()
