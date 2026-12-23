from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage


def open_cart_with(inventory, products) -> CartPage:
    for product in products:
        inventory.add_to_cart(product)
    inventory.open_cart()
    cart = CartPage(inventory.driver)
    assert cart.is_loaded(), "Precondition failed: cart page did not open"
    return cart


def reach_checkout_info(inventory, products) -> CheckoutPage:
    cart = open_cart_with(inventory, products)
    cart.click_checkout()
    checkout = CheckoutPage(inventory.driver)
    assert checkout.is_loaded(), "Precondition failed: checkout information page did not open"
    return checkout


def reach_overview(inventory, products, customer=None) -> OverviewPage:
    checkout = reach_checkout_info(inventory, products)
    checkout.submit_info(**(customer or config.CUSTOMER))
    overview = OverviewPage(inventory.driver)
    assert overview.is_loaded(), "Precondition failed: checkout overview page did not open"
    return overview


def complete_order(inventory, products) -> CompletePage:
    overview = reach_overview(inventory, products)
    overview.click_finish()
    complete = CompletePage(inventory.driver)
    assert complete.is_loaded(), "Precondition failed: order was not completed"
    return complete


def login_as(driver, username) -> InventoryPage:
    LoginPage(driver).open().login(username, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded(timeout=config.SLOW_WAIT), f"Precondition failed: {username} could not log in"
    return inventory
