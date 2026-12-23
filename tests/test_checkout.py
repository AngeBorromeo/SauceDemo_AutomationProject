import pytest

from config import config
from config.config import BACKPACK
from pages.overview_page import OverviewPage
from utilities.flows import login_as, reach_checkout_info

pytestmark = pytest.mark.checkout


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_chk_001_valid_information(driver, inventory_page):
    checkout = reach_checkout_info(inventory_page, [BACKPACK])
    checkout.submit_info(**config.CUSTOMER)
    assert OverviewPage(driver).is_loaded()


@pytest.mark.negative
@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        pytest.param("", "Borromeo", "6000", config.MSG_FIRST_NAME_REQUIRED,
                     id="TC-CHK-002-empty-first-name"),
        pytest.param("Angelica", "", "6000", config.MSG_LAST_NAME_REQUIRED,
                     id="TC-CHK-003-empty-last-name"),
        pytest.param("Angelica", "Borromeo", "", config.MSG_POSTAL_REQUIRED,
                     id="TC-CHK-004-empty-postal-code"),
        pytest.param("", "", "", config.MSG_FIRST_NAME_REQUIRED,
                     id="TC-CHK-005-all-fields-empty"),
    ],
)
def test_checkout_required_fields(driver, inventory_page, first, last, postal, expected_error):
    checkout = reach_checkout_info(inventory_page, [BACKPACK])
    checkout.submit_info(first, last, postal)
    assert checkout.is_error_displayed()
    assert expected_error in checkout.get_error_message()
    assert "checkout-step-two" not in driver.current_url, "Checkout must not continue"


@pytest.mark.positive
def test_tc_chk_006_numeric_postal_code(driver, inventory_page):
    checkout = reach_checkout_info(inventory_page, [BACKPACK])
    checkout.submit_info("Angelica", "Borromeo", "6000")
    assert OverviewPage(driver).is_loaded()


@pytest.mark.parametrize(
    "first, last, postal",
    [
        pytest.param("Angelica@123", "Borromeo#", "6000", id="TC-CHK-007-special-characters"),
        pytest.param("AngelicaAngelicaAngelica", "BorromeoBorromeoBorromeo", "6000",
                     id="TC-CHK-008-long-values"),
    ],
)
def test_checkout_unusual_input(driver, inventory_page, first, last, postal):
    checkout = reach_checkout_info(inventory_page, [BACKPACK])
    checkout.submit_info(first, last, postal)
    accepted = OverviewPage(driver).is_loaded(timeout=5)
    rejected = (not accepted) and checkout.is_error_displayed()
    print(f"[OBSERVATION] accepted={accepted}, rejected_with_error={rejected}")
    assert accepted or rejected, "Neither overview nor validation error was displayed"


def test_tc_chk_009_problem_user_last_name(driver):
    inventory = login_as(driver, "problem_user")
    checkout = reach_checkout_info(inventory, [BACKPACK])
    checkout.fill_info(**config.CUSTOMER)
    expected = (config.CUSTOMER["first_name"], config.CUSTOMER["last_name"],
                config.CUSTOMER["postal_code"])
    assert checkout.get_field_values() == expected, \
        f"Fields did not keep the typed values: {checkout.get_field_values()}"
