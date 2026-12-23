from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def is_loaded(self, timeout=None):
        return self.page_ready("checkout-step-one", "Checkout: Your Information", timeout)

    def fill_info(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def get_field_values(self):
        return tuple(self.find(f).get_attribute("value")
                     for f in (self.FIRST_NAME, self.LAST_NAME, self.POSTAL_CODE))

    def click_continue(self):
        self.click(self.CONTINUE)

    def submit_info(self, first_name, last_name, postal_code):
        self.fill_info(first_name, last_name, postal_code)
        self.click_continue()

    def is_error_displayed(self, timeout=3):
        return self.is_displayed(self.ERROR, timeout)

    def get_error_message(self):
        return self.get_text(self.ERROR)
