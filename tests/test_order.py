import time

import pytest

from config import config
from config.config import BACKPACK
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utilities.flows import complete_order

pytestmark = pytest.mark.order


@pytest.mark.smoke
def test_tc_ord_001_complete_order(driver, inventory_page):
    complete = complete_order(inventory_page, [BACKPACK])
    assert "checkout-complete" in driver.current_url
    assert complete.get_title_text() == "Checkout: Complete!"


def test_tc_ord_002_confirmation_message(inventory_page):
    complete = complete_order(inventory_page, [BACKPACK])
    assert complete.get_confirmation_message() == config.MSG_ORDER_COMPLETE


def test_tc_ord_003_back_home(inventory_page):
    complete = complete_order(inventory_page, [BACKPACK])
    complete.click_back_home()
    assert inventory_page.is_loaded()


def test_tc_ord_006_cart_empty_after_order(inventory_page):
    complete = complete_order(inventory_page, [BACKPACK])
    complete.click_back_home()
    assert inventory_page.is_loaded()
    assert inventory_page.get_cart_count() == 0, "Cart badge should be empty after the order"


def test_tc_ord_011_performance_glitch_login_time(driver):
    login = LoginPage(driver).open()
    started = time.perf_counter()
    login.login("performance_glitch_user", config.PASSWORD)
    assert InventoryPage(driver).is_loaded(timeout=config.SLOW_WAIT), "Inventory never loaded"
    elapsed = time.perf_counter() - started
    assert elapsed <= config.MAX_LOGIN_SECONDS, \
        f"Login took {elapsed:.1f}s (limit {config.MAX_LOGIN_SECONDS}s)"
