import pytest

from config import config
from config.config import BACKPACK, BIKE_LIGHT, BOLT_SHIRT
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.flows import open_cart_with

pytestmark = pytest.mark.cart


@pytest.mark.smoke
def test_tc_cart_001_open_cart(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    assert cart.get_item_names() == [BACKPACK]


def test_tc_cart_002_selected_product_in_cart(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    assert BACKPACK in cart.get_item_names()


def test_tc_cart_003_cart_price_matches_inventory(inventory_page):
    inventory_price = inventory_page.get_price(BACKPACK)
    cart = open_cart_with(inventory_page, [BACKPACK])
    assert cart.get_item_price(BACKPACK) == inventory_price


def test_tc_cart_004_remove_product(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    cart.remove_item(BACKPACK)
    assert cart.get_item_names() == []


def test_tc_cart_005_remove_all_products(inventory_page):
    products = [BACKPACK, BIKE_LIGHT, BOLT_SHIRT]
    cart = open_cart_with(inventory_page, products)
    for product in products:
        cart.remove_item(product)
    assert cart.get_item_names() == []
    assert cart.get_cart_count() == 0, "Cart badge should disappear"


def test_tc_cart_006_continue_shopping(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    cart.click_continue_shopping()
    assert inventory_page.is_loaded()


@pytest.mark.smoke
def test_tc_cart_007_proceed_to_checkout(driver, inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    cart.click_checkout()
    assert CheckoutPage(driver).is_loaded()


def test_tc_cart_008_badge_quantity(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    assert inventory_page.get_cart_count() == 2


def test_tc_cart_009_multiple_products_in_cart(inventory_page):
    products = [BACKPACK, BIKE_LIGHT, BOLT_SHIRT]
    cart = open_cart_with(inventory_page, products)
    assert sorted(cart.get_item_names()) == sorted(products)


def test_tc_cart_010_cart_after_refresh(inventory_page):
    products = [BACKPACK, BIKE_LIGHT]
    cart = open_cart_with(inventory_page, products)
    cart.refresh()
    assert cart.is_loaded()
    assert sorted(cart.get_item_names()) == sorted(products)


def test_tc_cart_011_cart_after_continue_shopping(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    cart.click_continue_shopping()
    assert inventory_page.is_loaded()
    inventory_page.open_cart()
    assert cart.is_loaded()
    assert cart.get_item_names() == [BACKPACK]


@pytest.mark.negative
def test_tc_cart_012_checkout_with_empty_cart(driver, inventory_page):
    cart = open_cart_with(inventory_page, [])
    assert cart.get_item_names() == [], "Cart should contain no products"
    if not cart.is_checkout_available():
        return
    cart.click_checkout()
    checkout = CheckoutPage(driver)
    if not checkout.is_loaded(timeout=3):
        return
    checkout.submit_info(**config.CUSTOMER)
    overview = OverviewPage(driver)
    if not overview.is_loaded(timeout=3):
        return
    overview.click_finish()
    assert not CompletePage(driver).is_loaded(timeout=3), \
        "DEFECT: an order with an empty cart was completed"


def test_tc_cart_013_badge_after_removing_product(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK, BIKE_LIGHT])
    assert cart.get_cart_count() == 2
    cart.remove_item(BACKPACK)
    assert cart.get_cart_count() == 1


def test_tc_cart_014_description_matches_inventory(inventory_page):
    inventory_description = inventory_page.get_description(BACKPACK)
    cart = open_cart_with(inventory_page, [BACKPACK])
    assert cart.get_item_description(BACKPACK) == inventory_description


def test_tc_cart_015_browser_back_from_cart(driver, inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK])
    cart.back()
    assert inventory_page.is_loaded()
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.is_remove_visible(BACKPACK)


def test_tc_cart_016_add_same_product_once(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.is_remove_visible(BACKPACK), "Button should change to Remove"
    assert not inventory_page.is_add_visible(BACKPACK), "Add to cart must no longer be shown"
    assert inventory_page.get_cart_count() == 1
    cart = open_cart_with(inventory_page, [])
    assert cart.get_item_names() == [BACKPACK]


def test_tc_cart_017_add_all_products(inventory_page):
    all_products = inventory_page.get_product_names()
    cart = open_cart_with(inventory_page, all_products)
    assert len(cart.get_item_names()) == 6
    assert cart.get_cart_count() == 6


def test_tc_cart_018_other_products_remain(inventory_page):
    cart = open_cart_with(inventory_page, [BACKPACK, BIKE_LIGHT, BOLT_SHIRT])
    cart.remove_item(BIKE_LIGHT)
    assert sorted(cart.get_item_names()) == sorted([BACKPACK, BOLT_SHIRT])


@pytest.mark.negative
def test_tc_cart_019_cart_access_after_logout(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.logout()
    login = LoginPage(driver)
    assert login.is_loaded()
    for url in (config.INVENTORY_URL, config.CART_URL):
        driver.get(url)
        assert login.is_loaded(), f"Protected page {url} was accessible after logout"
        assert config.MSG_NOT_LOGGED_IN in login.get_error_message()


def test_tc_cart_020_remove_from_product_details(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    details = inventory_page.open_product(BACKPACK)
    assert details.get_action_button_text() == "Remove"
    details.click_action_button()
    assert details.get_cart_count() == 0
    details.open_cart()
    cart = CartPage(inventory_page.driver)
    assert cart.is_loaded()
    assert cart.get_item_names() == []
