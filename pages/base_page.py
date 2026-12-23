from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    MENU_CLOSE = (By.ID, "react-burger-cross-btn")
    MENU_ITEMS = (By.CSS_SELECTOR, ".bm-item-list a")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_LINK = (By.ID, "reset_sidebar_link")

    def __init__(self, driver, timeout=config.EXPLICIT_WAIT):
        self.driver = driver
        self.timeout = timeout

    def _wait(self, timeout=None):
        return WebDriverWait(self.driver, timeout or self.timeout)

    def find(self, locator, timeout=None):
        try:
            return self._wait(timeout).until(EC.visibility_of_element_located(locator))
        except TimeoutException as exc:
            raise TimeoutException(
                f"Element {locator} not visible. URL: {self.driver.current_url}"
            ) from exc

    def find_all(self, locator, timeout=None):
        try:
            return self._wait(timeout).until(EC.presence_of_all_elements_located(locator))
        except TimeoutException as exc:
            raise TimeoutException(
                f"Elements {locator} not found. URL: {self.driver.current_url}"
            ) from exc

    def is_displayed(self, locator, timeout=3):
        try:
            self._wait(timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_absent(self, locator, timeout=3):
        try:
            self._wait(timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click(self, locator, timeout=None):
        for attempt in range(2):
            try:
                self._wait(timeout).until(EC.element_to_be_clickable(locator)).click()
                return
            except (StaleElementReferenceException, ElementClickInterceptedException):
                if attempt == 1:
                    raise
            except TimeoutException as exc:
                raise TimeoutException(
                    f"Element {locator} not clickable. URL: {self.driver.current_url}"
                ) from exc

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        if text:
            element.send_keys(text)

    def get_text(self, locator):
        return self._wait().until(
            lambda d: d.find_element(*locator).is_displayed() and d.find_element(*locator).text)

    def page_ready(self, url_part, title, timeout=None):
        wait = WebDriverWait(self.driver, timeout or self.timeout,
                             ignored_exceptions=[StaleElementReferenceException])
        try:
            return wait.until(lambda d: url_part in d.current_url
                              and d.find_element(*self.PAGE_TITLE).text == title)
        except TimeoutException:
            return False

    def open_url(self, url):
        self.driver.get(url)

    def back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    @property
    def current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, fragment, timeout=None):
        try:
            self._wait(timeout).until(EC.url_contains(fragment))
            return True
        except TimeoutException:
            return False

    def get_title_text(self):
        return self.get_text(self.PAGE_TITLE)

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART_LINK)

    def open_menu(self):
        self.click(self.MENU_BUTTON)
        self.find(self.LOGOUT_LINK)

    def close_menu(self):
        self.click(self.MENU_CLOSE)

    def get_menu_items(self):
        self.find(self.LOGOUT_LINK)
        return [e.text.strip() for e in self.driver.find_elements(*self.MENU_ITEMS)]

    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def reset_app_state(self):
        self.open_menu()
        self.click(self.RESET_LINK)
