# SauceDemo Automation Project
Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver
Case study: https://www.saucedemo.com/ (Swag Labs)

## Requirements
- Python 3.9+ , Google Chrome (Firefox optional)
- Selenium 4.6+ downloads the matching browser driver automatically (no manual chromedriver).

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

## Run
```bash
pytest                                   # all tests + HTML report (reports/test_report.html)
pytest tests/test_login.py               # one module
pytest -m smoke                          # only smoke tests
pytest -k "TC-LOGIN-006"                 # one test case by ID
pytest --headless                        # no browser window
pytest --browser=firefox                 # cross-browser run
pytest -n 4                              # parallel (pytest-xdist)
pytest --reruns 1                        # rerun failures once (pytest-rerunfailures)
```

## Structure
| Folder / file | Purpose |
|---|---|
| config/config.py | URLs, credentials, expected products/prices/messages |
| pages/ | Page Object Model classes (BasePage + one class per page) |
| tests/ | Test scripts (81 test cases, IDs in test names / parametrize ids) |
| utilities/helpers.py, flows.py | Pure helpers (tax, price parsing) and reusable multi-page flows |
| conftest.py | Browser fixture, page fixtures, --browser/--headless options, screenshot-on-failure |
| reports/ | HTML report | 
| screenshots/ | Failure screenshots (unique name per test, safe for xdist) |

## Test case -> file map
| Module | IDs | File |
|---|---|---|
| Login | TC-LOGIN-001..012 | tests/test_login.py |
| Inventory | TC-PROD-001..020 | tests/test_inventory.py |
| Cart | TC-CART-001..020 | tests/test_cart.py |
| Checkout info | TC-CHK-001..009 | tests/test_checkout.py |
| Checkout overview | TC-OVR-001..009 | tests/test_overview.py |
| Order / Logout | TC-ORD-001..011 | tests/test_order.py, tests/test_logout.py |

## Pass rate
Pass Rate = Passed / (Passed + Failed) x 100  (skipped tests excluded)

## Notes
- A failing test is not automatically an application bug. Check the screenshot first:
  script problem (locator/timing) vs. real defect. Record real defects in BUG_REPORTS.
- Some tests are expected to FAIL because SauceDemo behaves differently from the expected result
  (see BUG_REPORTS). Do not edit them just to make them pass.

## Update the documents with your own results
```bash
pip install python-docx
pytest --junitxml=reports/results.xml
python utilities/update_docs.py reports/results.xml ../TEST_CASES/TestCases_81.docx
```
This fills Actual Result, Status and Remarks in the test case document from your run.
