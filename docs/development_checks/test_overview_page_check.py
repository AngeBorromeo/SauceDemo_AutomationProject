from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def _login(driver):
    LoginPage(driver).load().login(config.USERS["standard"], config.PASSWORD)
    return InventoryPage(driver)


def _open_overview(driver):
    inventory = _login(driver)
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.open_cart()
    CartPage(driver).checkout()
    CheckoutPage(driver).submit_info(**config.CHECKOUT_INFO)
    page = OverviewPage(driver)
    assert page.is_loaded(), "Overview page did not load"
    return page


def test_overview_details_and_totals(driver):
    page = _open_overview(driver)
    assert page.get_item_names() == [BACKPACK, BIKE_LIGHT]
    assert page.get_item_quantities() == ["1", "1"]
    print("\nPayment:", page.get_payment_info())
    print("Shipping:", page.get_shipping_info())
    item_total, tax, total = page.get_item_total(), page.get_tax(), page.get_total()
    print("Item total / Tax / Total:", item_total, tax, total)
    assert round(sum(page.get_item_prices()), 2) == item_total
    assert round(item_total + tax, 2) == total


def test_finish_completes_order(driver):
    page = _open_overview(driver)
    page.finish()
    assert page.is_order_complete()
    print("\nHeader:", page.get_complete_header())
    print("Text:", page.get_complete_text())
    page.back_to_products()
    assert InventoryPage(driver).is_loaded()


def test_cancel_returns_to_inventory(driver):
    page = _open_overview(driver)
    page.cancel()
    page.wait_for_url_contains("inventory")


def test_logout_returns_to_login(driver):
    inventory = _login(driver)
    inventory.logout()
    assert LoginPage(driver).is_login_form_displayed()
    assert driver.current_url == config.BASE_URL