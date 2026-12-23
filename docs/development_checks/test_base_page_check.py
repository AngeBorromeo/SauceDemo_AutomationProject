from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


def test_base_page_actions(driver):
    page = BasePage(driver)
    page.open(config.BASE_URL)
    page.type_text((By.ID, "user-name"), config.USERS["standard"])
    page.type_text((By.ID, "password"), config.PASSWORD)
    page.click((By.ID, "login-button"))

    page.wait_for_url_contains("inventory")
    assert page.is_displayed((By.ID, "inventory_container")), "Inventory not shown"
    assert not page.is_displayed((By.ID, "no-such-element"), timeout=1)