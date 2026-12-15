from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEM_NAMES = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    ITEMS = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, '[data-test="checkout"]')

    def wait_until_loaded(self):
        # only the cart page has the title "Your Cart" (the products page says "Products")
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Your Cart"))

    def item_names(self):
        self.wait_until_loaded()
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAMES)]

    def item_count(self):
        self.wait_until_loaded()
        return len(self.driver.find_elements(*self.ITEMS))

    def remove(self, slug):
        self.wait_until_loaded()
        locator = (By.CSS_SELECTOR, f'[data-test="remove-{slug}"]')
        self.click(locator)
        self.wait.until(EC.invisibility_of_element_located(locator))

    def checkout(self):
        self.wait_until_loaded()
        self.click(self.CHECKOUT_BUTTON)