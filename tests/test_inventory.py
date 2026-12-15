import pytest

from utils.test_data import TOTAL_PRODUCTS


@pytest.mark.regression
def test_all_products_displayed(inventory):
    assert len(inventory.product_names()) == TOTAL_PRODUCTS


@pytest.mark.regression
def test_sort_price_low_to_high(inventory):
    inventory.sort_by("lohi")
    prices = inventory.product_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_price_high_to_low(inventory):
    inventory.sort_by("hilo")
    prices = inventory.product_prices()
    assert prices == sorted(prices, reverse=True)


@pytest.mark.regression
def test_sort_name_z_to_a(inventory):
    inventory.sort_by("za")
    names = inventory.product_names()
    assert names == sorted(names, reverse=True)
