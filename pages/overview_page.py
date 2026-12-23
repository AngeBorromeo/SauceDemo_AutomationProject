from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import parse_money


class OverviewPage(BasePage):
    ITEM_NAME = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH = (By.ID, "finish")
    CANCEL = (By.ID, "cancel")

    def is_loaded(self, timeout=None):
        return self.page_ready("checkout-step-two", "Checkout: Overview", timeout)

    def get_item_names(self):
        return [e.text for e in self.find_all(self.ITEM_NAME)]

    def get_item_prices(self):
        return [Decimal(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICE)]

    def get_subtotal(self) -> Decimal:
        return parse_money(self.get_text(self.SUBTOTAL))

    def get_tax(self) -> Decimal:
        return parse_money(self.get_text(self.TAX))

    def get_total(self) -> Decimal:
        return parse_money(self.get_text(self.TOTAL))

    def click_finish(self):
        self.click(self.FINISH)

    def click_cancel(self):
        self.click(self.CANCEL)
