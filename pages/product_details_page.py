from decimal import Decimal

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".inventory_details_name")
    DESCRIPTION = (By.CSS_SELECTOR, ".inventory_details_desc")
    PRICE = (By.CSS_SELECTOR, ".inventory_details_price")
    IMAGE = (By.CSS_SELECTOR, "img.inventory_details_img")
    BACK = (By.ID, "back-to-products")
    ACTION_BUTTON = (By.CSS_SELECTOR, "button.btn_inventory")

    def is_loaded(self, timeout=None):
        try:
            self._wait(timeout).until(lambda d: "inventory-item.html" in d.current_url)
            self.find(self.NAME, timeout)
            return True
        except TimeoutException:
            return False

    def get_name(self):
        return self.get_text(self.NAME)

    def get_description(self):
        return self.get_text(self.DESCRIPTION)

    def get_price(self):
        return Decimal(self.get_text(self.PRICE).replace("$", ""))

    def is_image_displayed(self):
        return self.find(self.IMAGE).is_displayed()

    def get_action_button_text(self):
        return self.get_text(self.ACTION_BUTTON)

    def click_action_button(self):
        self.click(self.ACTION_BUTTON)

    def click_back_to_products(self):
        self.click(self.BACK)
