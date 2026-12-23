import pytest

from config import config
from config.config import BACKPACK, BIKE_LIGHT, BOLT_SHIRT
from utilities.flows import login_as
from utilities.helpers import money

pytestmark = pytest.mark.inventory


@pytest.mark.smoke
def test_tc_prod_001_inventory_page_loads(driver, inventory_page):
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_title_text() == "Products"


def test_tc_prod_002_product_count(inventory_page):
    assert inventory_page.get_product_count() == 6


def test_tc_prod_003_product_names(inventory_page):
    names = inventory_page.get_product_names()
    assert all(n.strip() for n in names), "A product name is empty"
    assert sorted(names) == sorted(config.PRODUCTS.keys())


def test_tc_prod_004_product_prices(inventory_page):
    names = inventory_page.get_product_names()
    prices = inventory_page.get_product_prices()
    assert len(prices) == 6
    actual = dict(zip(names, prices))
    expected = {n: money(p) for n, p in config.PRODUCTS.items()}
    assert actual == expected


@pytest.mark.smoke
def test_tc_prod_005_add_one_product(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.is_remove_visible(BACKPACK)


def test_tc_prod_006_add_multiple_products(inventory_page):
    for product in (BACKPACK, BIKE_LIGHT, BOLT_SHIRT):
        inventory_page.add_to_cart(product)
    assert inventory_page.get_cart_count() == 3


def test_tc_prod_007_remove_product_from_inventory(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.get_cart_count() == 1
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.get_cart_count() == 0
    assert inventory_page.is_add_visible(BACKPACK)


@pytest.mark.parametrize(
    "option, key, reverse",
    [
        pytest.param("az", "name", False, id="TC-PROD-008-name-a-to-z"),
        pytest.param("za", "name", True, id="TC-PROD-009-name-z-to-a"),
        pytest.param("lohi", "price", False, id="TC-PROD-010-price-low-to-high"),
        pytest.param("hilo", "price", True, id="TC-PROD-011-price-high-to-low"),
    ],
)
def test_sort_products(inventory_page, option, key, reverse):
    inventory_page.sort_by(option)
    actual = (inventory_page.get_product_names() if key == "name"
              else inventory_page.get_product_prices())
    assert actual == sorted(actual, reverse=reverse)


def test_tc_prod_012_product_images(inventory_page):
    states = inventory_page.get_images_loaded()
    assert len(states) == 6
    assert all(states), f"Broken/missing images detected: {states}"


def test_tc_prod_013_product_descriptions(inventory_page):
    descriptions = inventory_page.get_product_descriptions()
    assert len(descriptions) == 6
    assert all(d.strip() for d in descriptions)


def test_tc_prod_014_product_details_navigation(inventory_page):
    expected_desc = inventory_page.get_description(BACKPACK)
    expected_price = inventory_page.get_price(BACKPACK)
    details = inventory_page.open_product(BACKPACK)
    assert details.get_name() == BACKPACK
    assert details.get_description() == expected_desc
    assert details.get_price() == expected_price
    assert details.is_image_displayed()


def test_tc_prod_015_back_to_products(inventory_page):
    details = inventory_page.open_product(BACKPACK)
    details.click_back_to_products()
    assert inventory_page.is_loaded()


def test_tc_prod_016_sorting_keeps_cart_items(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.sort_by("az")
    names = inventory_page.get_product_names()
    assert names == sorted(names)
    assert inventory_page.get_cart_count() == 1
    assert inventory_page.is_remove_visible(BACKPACK)


def test_tc_prod_017_problem_user_images(driver):
    inventory = login_as(driver, "problem_user")
    sources = inventory.get_image_sources()
    assert len(set(sources)) == 6, f"Expected 6 different product images, got {len(set(sources))}"


def test_tc_prod_018_problem_user_sorting(driver):
    inventory = login_as(driver, "problem_user")
    inventory.sort_by("za")
    names = inventory.get_product_names()
    assert names == sorted(names, reverse=True), f"Z to A sorting not applied: {names}"


def test_tc_prod_019_error_user_add_all(driver):
    inventory = login_as(driver, "error_user")
    for product in config.PRODUCTS:
        inventory.add_to_cart(product)
    assert inventory.get_cart_count() == 6, f"Only {inventory.get_cart_count()} of 6 products were added"


def test_tc_prod_020_visual_user_prices(driver):
    inventory = login_as(driver, "visual_user")
    actual = dict(zip(inventory.get_product_names(), inventory.get_product_prices()))
    expected = {n: money(p) for n, p in config.PRODUCTS.items()}
    assert actual == expected, f"Displayed prices differ from the catalogue: {actual}"
