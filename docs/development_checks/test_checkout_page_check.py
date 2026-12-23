from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def _open_checkout(driver):
    LoginPage(driver).load().login(config.USERS["standard"], config.PASSWORD)
    inventory = InventoryPage(driver)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    CartPage(driver).checkout()
    page = CheckoutPage(driver)
    assert page.is_loaded(), "Checkout information page did not load"
    return page


def test_valid_info_continues(driver):
    page = _open_checkout(driver)
    page.submit_info(**config.CHECKOUT_INFO)
    page.wait_for_url_contains("checkout-step-two")


def test_missing_fields_show_errors(driver):
    page = _open_checkout(driver)

    page.submit_info("", "", "")
    assert page.is_error_displayed()
    print("\nAll empty:", page.get_error_message())

    page.submit_info("Juan", "", "")
    print("No last name:", page.get_error_message())

    page.submit_info("Juan", "Dela Cruz", "")
    print("No postal code:", page.get_error_message())


def test_cancel_returns_to_cart(driver):
    page = _open_checkout(driver)
    page.cancel()
    page.wait_for_url_contains("cart")