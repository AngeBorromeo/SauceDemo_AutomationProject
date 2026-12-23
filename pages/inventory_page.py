from decimal import Decimal

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from pages.product_details_page import ProductDetailsPage
from utilities.helpers import product_slug


def _item(name):
    return (
        "//div[contains(concat(' ', normalize-space(@class), ' '), ' inventory_item ')]"
        f"[.//div[contains(@class,'inventory_item_name')][normalize-space()='{name}']]"
    )


class InventoryPage(BasePage):
    ITEM = (By.CLASS_NAME, "inventory_item")
    NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICE = (By.CLASS_NAME, "inventory_item_price")
    DESCRIPTION = (By.CLASS_NAME, "inventory_item_desc")
    IMAGE = (By.CSS_SELECTOR, "img.inventory_item_img")
    SORT = (By.CLASS_NAME, "product_sort_container")

    def is_loaded(self, timeout=None):
        try:
            self._wait(timeout).until(lambda d: "inventory.html" in d.current_url)
            self.find(self.ITEM, timeout)
            return True
        except TimeoutException:
            return False

    def get_product_names(self):
        return [e.text for e in self.find_all(self.NAME)]

    def get_product_prices(self):
        return [Decimal(e.text.replace("$", "")) for e in self.find_all(self.PRICE)]

    def get_product_descriptions(self):
        return [e.text for e in self.find_all(self.DESCRIPTION)]

    def get_product_count(self):
        return len(self.find_all(self.ITEM))

    def get_price(self, name):
        return Decimal(self.find((By.XPATH, _item(name) + "//div[@class='inventory_item_price']")).text.replace("$", ""))

    def get_description(self, name):
        return self.find((By.XPATH, _item(name) + "//div[@class='inventory_item_desc']")).text

    def get_images_loaded(self):
        script = "return arguments[0].complete && arguments[0].naturalWidth > 0;"

        def states(_):
            return [self.driver.execute_script(script, img) for img in self.find_all(self.IMAGE)]

        try:
            self._wait(10).until(lambda d: all(states(d)))
        except TimeoutException:
            pass
        return states(None)

    def get_image_sources(self):
        return [e.get_attribute("src") for e in self.find_all(self.IMAGE)]

    def add_to_cart(self, name):
        self.click((By.ID, f"add-to-cart-{product_slug(name)}"))

    def remove_from_cart(self, name):
        self.click((By.ID, f"remove-{product_slug(name)}"))

    def is_remove_visible(self, name):
        return self.is_displayed((By.ID, f"remove-{product_slug(name)}"))

    def is_add_visible(self, name):
        return self.is_displayed((By.ID, f"add-to-cart-{product_slug(name)}"))

    def sort_by(self, value):
        Select(self.find(self.SORT)).select_by_value(value)

    def open_product(self, name):
        self.click((By.XPATH, _item(name) + "//div[contains(@class,'inventory_item_name')]"))
        details = ProductDetailsPage(self.driver)
        assert details.is_loaded(), f"Product details page for {name} did not open"
        return details
