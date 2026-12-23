# Technical Documentation

**Project:** Design and Implementation of an Automated Software Testing Framework
Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo
E-Commerce Application
**Course:** IT-TESTQUA31 - Testing and Quality Assurance

## 1. Project Overview

This project is an automated testing framework for SauceDemo (Swag Labs), a
public demo e-commerce web application. The framework drives a real Chrome
browser through Selenium WebDriver, organises screen-specific code using the
Page Object Model, runs checks with Pytest, and produces an HTML report with
screenshots of failures.

## 2. Project Objectives

1. Build a maintainable automation framework that separates test logic from
   page interaction logic.
2. Provide reliable browser automation using explicit waits instead of fixed
   delays.
3. Capture evidence automatically: failure screenshots and an HTML report.
4. Support later design of at least 50 automated test cases across six modules
   (Phase 2).
5. Document the framework as it is built, so the documentation matches the code.

## 3. System Under Test

| Item | Detail |
|---|---|
| Application | SauceDemo (Swag Labs) |
| URL | https://www.saucedemo.com/ |
| Type | Public demo e-commerce web application |
| Test accounts | Six public demo accounts are defined in `config/config.py` (standard, locked out, problem, performance glitch, error, visual). Only `standard_user` and `locked_out_user` have been exercised so far. |

Screens covered by page objects: login, product inventory, shopping cart,
checkout information, checkout overview, and order completion. A side menu
with a logout link is available after login.

Application behaviour observed while verifying the framework:

- The inventory shows 6 products.
- A locked-out user sees: `Epic sadface: Sorry, this user has been locked out.`
- Checkout information validation messages: `Error: First Name is required`,
  `Error: Last Name is required`, `Error: Postal Code is required`.
- The overview shows payment `SauceCard #31337` and shipping
  `Free Pony Express Delivery!`; for two items the item total was 39.98,
  tax 3.20, and total 43.18.
- A completed order shows `Thank you for your order!`.

## 4. Software Requirements

| Requirement | Version used in development |
|---|---|
| Operating system | Windows 11 |
| Python | 3.13 |
| Google Chrome | Installed (ChromeDriver is downloaded automatically by Selenium Manager) |
| selenium | 4.54.0 (minimum 4.6) |
| pytest | 9.2.0 (minimum 7.0) |
| pytest-html | 4.2.0 (minimum 4.0) |
| IDE | PyCharm |
| Network | Internet access to saucedemo.com and for first-run driver download |

## 5. Functional Requirements (of the framework)

| ID | Requirement | Implemented in |
|---|---|---|
| FR-01 | Launch and close a fresh Chrome browser for each test | `conftest.py` (`driver` fixture) |
| FR-02 | Read settings (URL, users, timeouts, headless mode) from one place | `config/config.py` |
| FR-03 | Locate elements using ID, NAME, CSS selector, and XPath | Page objects in `pages/` |
| FR-04 | Wait for elements using explicit waits | `pages/base_page.py` |
| FR-05 | Provide one page object for each application screen | `pages/` |
| FR-06 | Provide reusable actions: open, find, click, type, read text, check visibility | `pages/base_page.py` |
| FR-07 | Capture a screenshot automatically when a test fails | `conftest.py`, `utilities/helpers.py` |
| FR-08 | Generate an HTML report for every run, including failure screenshots | `pytest.ini`, `conftest.py` |
| FR-09 | Support test categories through registered Pytest markers | `pytest.ini` |
| FR-10 | Support running without a visible browser | `config/config.py` (`HEADLESS`), `conftest.py` |

## 6. Non-Functional Requirements

| Quality | How the framework addresses it |
|---|---|
| Maintainability | Locators live in one page-object file per screen; a change on the site is fixed in one place |
| Readability | Descriptive names, short methods, docstrings on every module and key function |
| Reliability | Explicit waits, no `time.sleep()`; clear timeout messages naming the element and URL |
| Test independence | A new browser for every test (function-scoped fixture); no shared state |
| Reusability | Common actions are written once in `BasePage` and inherited |
| Diagnosability | Timeout errors include the locator and current URL; failures include a screenshot |
| Portability | Paths are built from the project location with `pathlib`; dependencies are listed in `requirements.txt` |
| Safety of evidence | A failed screenshot capture never hides the real test failure (it is wrapped in `try/except`) |

## 7. Technology Stack

| Component | Role |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Controls the Chrome browser |
| Pytest | Discovers and runs tests; provides fixtures and markers |
| pytest-html | Produces the self-contained HTML report |
| Page Object Model | Design pattern: one class per screen |
| Chrome / ChromeDriver | Browser under automation; driver obtained by Selenium Manager |
| Git and GitHub | Version control (repository set-up still to do) |



## 8. Framework Architecture

The framework is built in layers. Each layer only talks to the one below it.

```
  tests/                    (Phase 2: what to check, and the assertions)
     |
  pages/ (page objects)     LoginPage, InventoryPage, CartPage,
     |                      CheckoutPage, OverviewPage
  pages/base_page.py        shared actions with explicit waits
     |
  Selenium WebDriver        controls Chrome
     |
  Chrome  ->  SauceDemo

  Supporting files:  config/config.py (settings)
                     conftest.py (driver fixture + failure hook)
                     utilities/helpers.py (screenshots)
                     pytest.ini (Pytest + report settings)
```

Rule: tests never call Selenium directly. They call page-object methods, and
page objects call `BasePage` methods, which call Selenium.

## 9. Folder Structure

| Path | Responsibility |
|---|---|
| `config/config.py` | All settings: URL, test users, timeouts, folder paths, headless option |
| `pages/base_page.py` | Reusable Selenium actions with explicit waits |
| `pages/login_page.py` | Login screen |
| `pages/inventory_page.py` | Product list, add/remove, cart badge, sorting |
| `pages/cart_page.py` | Shopping cart |
| `pages/checkout_page.py` | Checkout information form |
| `pages/overview_page.py` | Checkout overview and order-complete screen |
| `utilities/helpers.py` | Screenshot saving and base64 conversion |
| `conftest.py` | `driver` fixture and failure-screenshot hook |
| `pytest.ini` | Test discovery path, default options, registered markers |
| `tests/` | Test cases (Phase 2) |
| `reports/` | Generated HTML report |
| `screenshots/` | Failure screenshots (PNG) |
| `docs/` | Documentation, file map, and `development_checks/` |
| `requirements.txt` | Package dependencies |

## 10. Page Object Model

**Idea:** each application screen is represented by one class. The class holds
the screen's locators and the actions a user can perform on it.

**Why:**
- If the site changes a locator, it is fixed in one file, not in every test.
- Test code reads like a user story (`login_page.login(user, password)`).
- Test logic is separated from page interaction logic.

**Rules followed in this project:**
1. Locators are class-level constants, written as `(By.ID, "user-name")`.
2. Page objects perform actions and report state. They contain no assertions;
   tests decide pass or fail.
3. Page objects do not create other page objects. A test creates the next
   page object after navigation.
4. Shared behaviour lives in `BasePage`; page classes inherit from it.

Example (from `pages/login_page.py`):

```python
class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    ...
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
```

**Locator strategies used:**

| Strategy | Used for | Example file |
|---|---|---|
| ID | Fields and buttons that have a unique id | `login_page.py`, `checkout_page.py` |
| NAME | Postal code input | `checkout_page.py` |
| CSS selector | Elements found through `data-test` attributes | `inventory_page.py`, `cart_page.py`, `overview_page.py` |
| XPath | The Add/Remove button inside the card of a named product | `base_page.py` (`product_button`) |

## 11. WebDriver and Pytest Implementation

### 11.1 WebDriver initialisation
`conftest.py` builds the Chrome options from `config.py`: optional headless
mode, a fixed window size, notifications disabled, and Chrome's password and
data-breach popups disabled so they cannot cover the page.

### 11.2 Explicit waits
All waiting is done in `BasePage` through `WebDriverWait` and Selenium's
expected conditions (`visibility_of_element_located`,
`element_to_be_clickable`, `url_contains`). The framework contains no
`time.sleep()` and no implicit wait. The default timeout is
`EXPLICIT_WAIT` (10 seconds) and can be overridden per call.

### 11.3 Exception handling

| Where | Behaviour |
|---|---|
| `BasePage._wait_until` | Converts a timeout into a clear `TimeoutException` naming the element and the current URL |
| `BasePage.is_displayed` | Returns `True`/`False`; never raises, for "should not be shown" checks |
| `BasePage.find_all_or_empty` | Returns `[]` instead of raising, for lists that may be empty (for example an empty cart) |
| `driver` fixture | `try/finally` guarantees the browser is closed even if setup or the test fails |
| Failure hook | Screenshot capture is wrapped in `try/except` so it can never hide the real failure |

### 11.4 Assertions and validation
Assertions are written in the tests (Phase 2) using plain Python `assert`
with explanatory messages. Page objects expose values to check, such as
`get_error_message()`, `get_cart_count()`, and `get_total()` (numeric values
for prices and totals, so arithmetic can be verified).

### 11.5 Parametrization
Provided by Pytest (`@pytest.mark.parametrize`) and planned for Phase 2.

### 11.6 Markers
`pytest.ini` registers markers for test types (smoke, positive, negative,
boundary, functional, ui, regression) and for the six modules (login,
inventory, cart, checkout_info, overview, completion). `--strict-markers` makes
Pytest fail on an unregistered marker, which catches typos. No test uses them
yet.

## 12. Fixture Lifecycle

The `driver` fixture is function-scoped, so each test gets its own browser.

1. Pytest sees a test with a parameter named `driver`.
2. Setup: the fixture builds the Chrome options and starts Chrome.
3. `yield`: the browser is handed to the test.
4. The test runs.
5. If the test failed, the `pytest_runtest_makereport` hook runs. The browser is
   still open at this point, so a screenshot shows the failure state.
6. Teardown: the `finally` block runs `browser.quit()`, whether the test
   passed or failed.

## 13. Screenshot Mechanism

1. After each setup or call phase, `pytest_runtest_makereport` receives the
   test report.
2. If the report shows a failure and the test used the `driver` fixture,
   `helpers.take_screenshot()` saves `screenshots/<test_name>_<timestamp>.png`.
   Characters other than letters, digits, `_` and `-` in the test name are
   replaced so the file name is valid on Windows.
3. The image is converted to base64 and attached to the report with
   `extras.png`, so the HTML report is a single self-contained file.
4. Passing tests create no screenshots.

## 14. Reporting Mechanism

`pytest.ini` adds `--html=reports/test_report.html --self-contained-html` to every
run, so a plain `pytest` produces the report. The report lists each test, its
result and duration, error details for failures, and the failure screenshot.
`-ra` prints a short summary of non-passing tests in the terminal. The report
file is overwritten on each run; the final run's report will be saved as
evidence in Phase 3.

## 15. Installation Instructions (Windows PowerShell)

1. Install Python 3 and Google Chrome.
2. Open the project folder in a terminal.
3. Create and activate a virtual environment:

```
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```
pip install -r requirements.txt
```

5. Check the setup:

```
python -c "from config import config; print(config.BASE_DIR)"
```

## 16. Execution Instructions

| Goal | Command |
|---|---|
| Run all tests in `tests/` | `pytest` |
| Run one file | `pytest path\to\test_file.py` |
| Show printed output | add `-s` |
| Run without a visible browser | `$env:HEADLESS="true"; pytest` |
| Run one category (once tests are marked) | `pytest -m negative` |

Open `reports/test_report.html` in a browser to view the report.

## 17. Current Status and Known Limitations

- All six page objects and the shared framework were verified against the live
  site with temporary scripts kept in `docs/development_checks/`.
- `tests/` is empty: the 50+ test cases belong to Phase 2.
- The GitHub repository has not been created yet.
- Each verification test took roughly 12 to 16 seconds (a new browser per test
  plus short waits), so a full 50-test run is expected to take several
  minutes. Headless mode ran correctly but was not measurably faster in a
  single trial.