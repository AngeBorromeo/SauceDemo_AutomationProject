from config import config
from pages.login_page import LoginPage


def test_deliberate_failure(driver):
    page = LoginPage(driver).load()
    page.login(config.USERS["locked_out"], config.PASSWORD)
    assert not page.is_error_displayed(), "Deliberate failure to test screenshots"