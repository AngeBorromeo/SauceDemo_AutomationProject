from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CompletePage(BasePage):
    HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME = (By.ID, "back-to-products")

    def is_loaded(self, timeout=None):
        return self.page_ready("checkout-complete", "Checkout: Complete!", timeout)

    def get_confirmation_message(self):
        return self.get_text(self.HEADER)

    def click_back_home(self):
        self.click(self.BACK_HOME)
