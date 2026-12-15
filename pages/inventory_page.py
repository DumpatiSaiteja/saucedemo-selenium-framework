from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEM_PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    SORT_DROPDOWN = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    CART_LINK = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def title(self):
        return self.text_of(self.TITLE)

    def product_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def product_prices(self):
        return [float(el.text.replace("$", "")) for el in self.find_all(self.ITEM_PRICES)]

    def sort_by(self, value):
        """value: 'az', 'za', 'lohi' or 'hilo'."""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(value)

    def add_to_cart(self, slug):
        self.click((By.CSS_SELECTOR, f'[data-test="add-to-cart-{slug}"]'))

    def remove_from_cart(self, slug):
        self.click((By.CSS_SELECTOR, f'[data-test="remove-{slug}"]'))

    def cart_count(self):
        if not self.is_present(self.CART_BADGE):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
