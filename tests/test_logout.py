import pytest

from config import config
from config.config import BACKPACK, BIKE_LIGHT
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.logout


@pytest.mark.smoke
def test_tc_ord_004_logout(driver, inventory_page):
    inventory_page.logout()
    login = LoginPage(driver)
    assert login.is_loaded()
    assert driver.current_url.rstrip("/") == config.BASE_URL.rstrip("/")


@pytest.mark.negative
def test_tc_ord_005_inventory_denied_after_logout(driver, inventory_page):
    inventory_page.logout()
    driver.get(config.INVENTORY_URL)
    login = LoginPage(driver)
    assert login.is_loaded(), "Inventory page must not be accessible after logout"
    assert config.MSG_NOT_LOGGED_IN in login.get_error_message()


def test_tc_ord_007_logout_via_sidebar(driver, inventory_page):
    inventory_page.open_menu()
    assert inventory_page.is_displayed(inventory_page.LOGOUT_LINK), "Logout link not visible"
    inventory_page.click(inventory_page.LOGOUT_LINK)
    assert LoginPage(driver).is_loaded()


@pytest.mark.positive
def test_tc_ord_008_login_again_after_logout(driver, inventory_page):
    inventory_page.logout()
    login = LoginPage(driver)
    assert login.is_loaded()
    login.login(config.USERNAME, config.PASSWORD)
    assert InventoryPage(driver).is_loaded()


def test_tc_ord_009_sidebar_options(inventory_page):
    inventory_page.open_menu()
    items = inventory_page.get_menu_items()
    for expected in ("All Items", "About", "Logout", "Reset App State"):
        assert expected in items, f"'{expected}' missing from sidebar: {items}"


def test_tc_ord_010_reset_app_state(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.get_cart_count() == 2
    inventory_page.reset_app_state()
    inventory_page.close_menu()
    assert inventory_page.get_cart_count() == 0, "Cart badge was not cleared"
    assert inventory_page.is_add_visible(BACKPACK), "Backpack button did not reset to 'Add to cart'"
    assert inventory_page.is_add_visible(BIKE_LIGHT), "Bike Light button did not reset to 'Add to cart'"
