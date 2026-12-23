import base64
import os
import re
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage

ROOT = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(ROOT, "screenshots")


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.BROWSER,
                     choices=("chrome", "firefox"), help="Browser to run tests on")
    parser.addoption("--headless", action="store_true", default=config.HEADLESS,
                     help="Run the browser without a visible window")


def pytest_configure(config):
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)


def pytest_html_report_title(report):
    report.title = "SauceDemo Automation Test Report"


def pytest_collection_modifyitems(items):
    for item in items:
        match = re.search(r"tc[-_]([a-z]+)[-_](\d{3})", item.name, re.IGNORECASE)
        if match:
            item.extra_keyword_matches.add(f"TC-{match[1].upper()}-{match[2]}")
        item.add_marker(pytest.mark.regression)


@pytest.fixture
def driver(request):
    name = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")
    try:
        if name == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("-headless")
            browser = webdriver.Firefox(options=options)
            browser.maximize_window()
        else:
            options = ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_argument("--disable-notifications")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option("prefs", {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            })
            if headless:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")
            browser = webdriver.Chrome(options=options)
    except WebDriverException as exc:
        pytest.fail(f"Could not start {name} browser: {exc.msg}", pytrace=False)

    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(driver):
    page = LoginPage(driver).open()
    page.login(config.USERNAME, config.PASSWORD)
    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "Precondition failed: could not log in as standard_user"
    return inventory


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver):
    return CheckoutPage(driver)


@pytest.fixture
def overview_page(driver):
    return OverviewPage(driver)


@pytest.fixture
def complete_page(driver):
    return CompletePage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when not in ("setup", "call") or not report.failed:
        return
    driver = item.funcargs.get("driver")
    if driver is None:
        return
    try:
        encoded = driver.get_screenshot_as_base64()
    except WebDriverException:
        return

    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)[-120:]
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = os.path.join(SCREENSHOT_DIR, f"{stamp}_pid{os.getpid()}_{safe_name}.png")
    with open(path, "wb") as file:
        file.write(base64.b64decode(encoded))

    try:
        from pytest_html import extras
        report.extras = getattr(report, "extras", []) + [extras.png(encoded)]
    except ImportError:
        pass
