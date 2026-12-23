from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")

    def open(self):
        self.open_url(config.BASE_URL)
        self.find(self.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_loaded(self, timeout=5):
        return self.is_displayed(self.LOGIN_BUTTON, timeout) and "inventory" not in self.current_url
