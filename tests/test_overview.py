import pytest

from config import config
from config.config import BACKPACK, BIKE_LIGHT, BOLT_SHIRT
from pages.complete_page import CompletePage
from pages.overview_page import OverviewPage
from utilities.flows import login_as, reach_checkout_info, reach_overview
from utilities.helpers import calculate_tax, money

pytestmark = pytest.mark.overview


def test_tc_ovr_001_items_displayed(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    assert overview.get_item_names() == [BACKPACK]


def test_tc_ovr_002_item_total(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    assert overview.get_subtotal() == money("29.99")


def test_tc_ovr_003_tax_calculation(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    assert overview.get_tax() == calculate_tax(overview.get_subtotal())


def test_tc_ovr_004_final_total(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    assert overview.get_total() == overview.get_subtotal() + overview.get_tax()
    assert overview.get_total() == money("32.39")


@pytest.mark.smoke
def test_tc_ovr_005_cancel_returns_to_inventory(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    overview.click_cancel()
    assert inventory_page.is_loaded()


@pytest.mark.smoke
def test_tc_ovr_006_finish_completes_order(driver, inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    overview.click_finish()
    assert CompletePage(driver).is_loaded()


def test_tc_ovr_007_subtotal_multiple_products(inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK, BIKE_LIGHT, BOLT_SHIRT])
    assert overview.get_subtotal() == money("55.97")


@pytest.mark.negative
def test_tc_ovr_008_cancel_does_not_complete_order(driver, inventory_page):
    overview = reach_overview(inventory_page, [BACKPACK])
    overview.click_cancel()
    assert inventory_page.is_loaded()
    assert "checkout-complete" not in driver.current_url
    assert not CompletePage(driver).is_displayed(CompletePage.HEADER, timeout=2)


def test_tc_ovr_009_error_user_finish(driver):
    inventory = login_as(driver, "error_user")
    checkout = reach_checkout_info(inventory, [BACKPACK])
    checkout.submit_info(**config.CUSTOMER)
    overview = OverviewPage(driver)
    assert overview.is_loaded(), "Checkout overview did not open"
    overview.click_finish()
    assert CompletePage(driver).is_loaded(timeout=5), "Finish did not complete the order"
