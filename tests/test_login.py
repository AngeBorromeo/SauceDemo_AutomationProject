import time

import pytest

from config import config
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.login


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_login_001_valid_credentials(driver, login_page):
    login_page.login(config.USERNAME, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "Inventory page was not displayed"
    assert "inventory.html" in driver.current_url
    assert inventory.get_title_text() == "Products"


@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        pytest.param("invalid_user", "secret_sauce", config.MSG_INVALID_LOGIN,
                     id="TC-LOGIN-002-invalid-username"),
        pytest.param("standard_user", "wrong_password", config.MSG_INVALID_LOGIN,
                     id="TC-LOGIN-003-invalid-password"),
        pytest.param("", "secret_sauce", config.MSG_USERNAME_REQUIRED,
                     id="TC-LOGIN-004-empty-username"),
        pytest.param("standard_user", "", config.MSG_PASSWORD_REQUIRED,
                     id="TC-LOGIN-005-empty-password"),
        pytest.param("locked_out_user", "secret_sauce", config.MSG_LOCKED_OUT,
                     id="TC-LOGIN-006-locked-out-user"),
        pytest.param("", "", config.MSG_USERNAME_REQUIRED,
                     id="TC-LOGIN-007-both-fields-empty"),
    ],
)
def test_login_rejected(driver, login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.get_error_message()
    assert "inventory.html" not in driver.current_url, "User must stay on the login page"


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_login_008_standard_user(driver, login_page):
    login_page.login("standard_user", config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    assert inventory.get_product_count() == 6


@pytest.mark.positive
@pytest.mark.parametrize(
    "username",
    [
        pytest.param("problem_user", id="TC-LOGIN-009-problem_user"),
        pytest.param("performance_glitch_user", id="TC-LOGIN-010-performance_glitch_user"),
        pytest.param("error_user", id="TC-LOGIN-011-error_user"),
        pytest.param("visual_user", id="TC-LOGIN-012-visual_user"),
    ],
)
def test_login_special_accounts(driver, login_page, username):
    started = time.time()
    login_page.login(username, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded(timeout=config.SLOW_WAIT), f"{username}: inventory page never loaded"
    elapsed = time.time() - started
    assert inventory.get_title_text() == "Products"
    print(f"[OBSERVATION] {username}: inventory loaded in {elapsed:.1f}s, "
          f"{inventory.get_product_count()} products, "
          f"{len(set(inventory.get_image_sources()))} unique image(s)")
