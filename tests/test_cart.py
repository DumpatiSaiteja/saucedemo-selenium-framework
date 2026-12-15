import pytest

from pages.cart_page import CartPage
from utils.test_data import BACKPACK, BIKE_LIGHT


@pytest.mark.regression
def test_add_single_item_updates_badge(inventory):
    inventory.add_to_cart(BACKPACK)
    assert inventory.cart_count() == 1


@pytest.mark.regression
def test_add_multiple_items_updates_badge(inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    assert inventory.cart_count() == 2


@pytest.mark.regression
def test_added_item_appears_in_cart(driver, inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    assert "Sauce Labs Backpack" in CartPage(driver).item_names()


@pytest.mark.regression
def test_remove_item_from_cart(driver, inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove(BACKPACK)
    assert cart.item_count() == 0
