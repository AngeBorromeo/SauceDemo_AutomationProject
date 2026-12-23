from config import config


def test_login_page_opens(driver):
    driver.get(config.BASE_URL)
    assert "Swag Labs" in driver.title, f"Unexpected page title: {driver.title}"