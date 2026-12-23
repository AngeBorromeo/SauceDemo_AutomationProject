from config import config
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def _login(driver):
    LoginPage(driver).load().login(config.USERS["standard"], config.PASSWORD)
    return InventoryPage(driver)


def test_cart_with_items(driver):
    inventory = _login(driver)
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.is_loaded(), "Cart title not shown"
    assert cart.get_item_names() == [BACKPACK, BIKE_LIGHT]
    assert cart.get_item_count() == 2
    assert cart.get_item_quantities() == ["1", "1"]
    print("\nCart prices:", cart.get_item_prices())

    cart.remove_item(BIKE_LIGHT)
    assert cart.get_item_names() == [BACKPACK]

    cart.continue_shopping()
    assert inventory.is_loaded()
    assert inventory.get_cart_count() == 1

    inventory.open_cart()
    cart.checkout()
    cart.wait_for_url_contains("checkout-step-one")


def test_empty_cart(driver):
    inventory = _login(driver)
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.is_loaded()
    assert cart.get_item_count() == 0
    assert cart.get_item_names() == []