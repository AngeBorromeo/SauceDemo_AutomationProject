from config import config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_inventory_page_works(driver):
    LoginPage(driver).load().login(config.USERS["standard"], config.PASSWORD)
    page = InventoryPage(driver)

    assert page.is_loaded(), "Products title not shown"
    print("\nNames:", page.get_item_names())
    print("Prices:", page.get_item_prices())
    assert page.get_item_count() == 6
    assert page.get_cart_count() == 0

    product = "Sauce Labs Backpack"
    assert page.get_button_text(product) == "Add to cart"
    page.add_to_cart(product)
    assert page.get_cart_count() == 1
    assert page.get_button_text(product) == "Remove"
    page.remove_from_cart(product)
    assert page.get_cart_count() == 0

    page.sort_by(page.SORT_PRICE_LOW_HIGH)
    prices = page.get_item_prices()
    assert prices == sorted(prices), f"Not sorted low to high: {prices}"