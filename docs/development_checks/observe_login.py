
import time

from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage
from pages.login_page import LoginPage

SCENARIOS = [
    ("wrong username", "wrong_user", config.PASSWORD),
    ("wrong password", config.USERS["standard"], "wrong_password"),
    ("both wrong", "wrong_user", "wrong_password"),
    ("empty username", "", config.PASSWORD),
    ("empty password", config.USERS["standard"], ""),
    ("both empty", "", ""),
    ("uppercase username", "STANDARD_USER", config.PASSWORD),
    ("uppercase password", config.USERS["standard"], "SECRET_SAUCE"),
    ("leading space in username", " standard_user", config.PASSWORD),
    ("trailing space in username", "standard_user ", config.PASSWORD),
]


def test_observe_login_messages(driver):
    page = LoginPage(driver)
    print()
    for label, username, password in SCENARIOS:
        page.load()
        page.login(username, password)
        if page.is_error_displayed():
            result = page.get_error_message()
        else:
            result = f"NO ERROR -> {page.get_current_url()}"
        print(f"{label:28} | {result}")


def test_observe_direct_access_and_ui(driver):
    page = LoginPage(driver)
    print()
    page.open(config.INVENTORY_URL)
    if page.is_error_displayed():
        print("Direct /inventory.html:", page.get_error_message())
    print("URL after direct access:", page.get_current_url())

    page.load()
    print("Password field type:", page.get_attribute(page.PASSWORD_INPUT, "type"))

    page.login("", "")
    try:
        page.click((By.CSS_SELECTOR, "[data-test='error-button']"))
        print("Error shown after clicking X:", page.is_error_displayed())
    except Exception as error:
        print("Close button problem:", error)


def test_observe_special_accounts(driver):
    print()
    for key in ("problem", "performance_glitch", "error", "visual"):
        page = LoginPage(driver)
        page.load()
        start = time.time()
        page.login(config.USERS[key], config.PASSWORD)
        try:
            page.wait_for_url_contains("inventory", timeout=config.SLOW_USER_WAIT)
            result = f"reached inventory in {time.time() - start:.1f}s"
        except Exception as error:
            result = f"did not reach inventory: {error}"
        print(f"{config.USERS[key]:26} | {result}")
        BasePage(driver).open(config.BASE_URL)