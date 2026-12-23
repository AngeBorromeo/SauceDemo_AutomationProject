from config import config
from pages.login_page import LoginPage


def test_valid_login_reaches_inventory(driver):
    page = LoginPage(driver).load()
    page.login(config.USERS["standard"], config.PASSWORD)
    page.wait_for_url_contains("inventory")
    assert "inventory.html" in page.get_current_url()


def test_locked_out_user_sees_error(driver):
    page = LoginPage(driver).load()
    page.login(config.USERS["locked_out"], config.PASSWORD)
    assert page.is_error_displayed(), "Error banner was not displayed"
    print("Error text:", page.get_error_message())