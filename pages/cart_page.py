from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import product_slug


def _cart_item(name):
    return (
        "//div[@class='cart_item']"
        f"[.//div[contains(@class,'inventory_item_name')][normalize-space()='{name}']]"
    )


class CartPage(BasePage):
    ITEM_NAME = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    ITEMS = (By.CLASS_NAME, "cart_item")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def is_loaded(self, timeout=None):
        return self.page_ready("cart.html", "Your Cart", timeout)

    def get_item_names(self):
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAME)]

    def get_item_price(self, name):
        text = self.find((By.XPATH, _cart_item(name) + "//div[@class='inventory_item_price']")).text
        return Decimal(text.replace("$", ""))

    def get_item_description(self, name):
        return self.find((By.XPATH, _cart_item(name) + "//div[@class='inventory_item_desc']")).text

    def remove_item(self, name):
        self.click((By.ID, f"remove-{product_slug(name)}"))

    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def click_checkout(self):
        self.click(self.CHECKOUT)

    def is_checkout_available(self):
        if not self.is_displayed(self.CHECKOUT, timeout=2):
            return False
        return self.driver.find_element(*self.CHECKOUT).is_enabled()
