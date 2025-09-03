from pages.home_page import HomePage
from utils.screenshot import take_screenshot

def test_homepage_opens(driver):
    try:
        home = HomePage(driver)
        home.open()
        assert "Insider" in driver.title
    except AssertionError:
        take_screenshot(driver, "test_homepage_opens_fail")
        raise
