from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    CONTINUE = (By.CSS_SELECTOR, '[data-test="continue"]')
    FINISH = (By.CSS_SELECTOR, '[data-test="finish"]')
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')
    CONFIRMATION = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def fill_info(self, first, last, postal):
        # empty strings are skipped so negative tests can leave a field blank
        if first:
            self.type(self.FIRST_NAME, first)
        if last:
            self.type(self.LAST_NAME, last)
        if postal:
            self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)

    def finish(self):
        self.click(self.FINISH)

    def error_message(self):
        return self.text_of(self.ERROR)

    def confirmation_text(self):
        return self.text_of(self.CONFIRMATION)
