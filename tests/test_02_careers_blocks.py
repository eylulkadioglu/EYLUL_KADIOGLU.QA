from pages.home_page import HomePage
from utils.screenshot import take_screenshot

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def test_careers_blocks_visible(driver):
    wait = WebDriverWait(driver, 12)

    try:
        # Open homepage
        home = HomePage(driver)
        home.open()

        # Navigate: Company → Careers 
        home.go_to_careers()

        # Confirm Careers page
        wait.until(lambda d: "careers" in d.current_url.lower())
        assert "careers" in driver.current_url.lower(), "Not on Careers page"

        # Checks: the three blocks 

        LOCATIONS_CANDIDATES = [
            (By.CSS_SELECTOR, "#career-our-location"),
            (By.XPATH, "//h2[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'location')]/ancestor::*[self::section or self::div][1]"),
            (By.XPATH, "//*[self::section or self::div][contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'location')"
                       " or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'location')]"),
        ]

        TEAMS_CANDIDATES = [
            (By.CSS_SELECTOR, "#career-our-teams"),
            (By.XPATH, "//h2[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'team')]/ancestor::*[self::section or self::div][1]"),
            (By.XPATH, "//*[self::section or self::div][contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'team')"
                       " or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'team')]"),
        ]
        TEAMS_CTA = (
            By.XPATH,
            "//*[self::a or self::button]"
            "[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'see all teams')]"
        )

        LIFE_CANDIDATES = [
            (By.CSS_SELECTOR, "[id*='life'][id*='insider']"),
            (By.XPATH, "//h2[contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'life')"
                       " and contains(translate(.,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'insider')]/ancestor::*[self::section or self::div][1]"),
            (By.XPATH, "//*[self::section or self::div][contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'life')"
                       " and contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'insider')]"),
        ]

        def wait_any_present(candidates, per_locator_timeout=3):
            """Return first element that appears from a list of locators (no scrolling)."""
            for locator in candidates:
                try:
                    return WebDriverWait(driver, per_locator_timeout).until(
                        EC.presence_of_element_located(locator)
                    )
                except TimeoutException:
                    continue
            return None

        # Locations
        loc_el = wait_any_present(LOCATIONS_CANDIDATES)
        assert loc_el is not None, "Locations block not found"
        assert loc_el.is_displayed(), "Locations block is not visible"

        # Teams 
        team_el = wait_any_present(TEAMS_CANDIDATES)
        if team_el is None:
            try:
                cta = WebDriverWait(driver, 2).until(EC.presence_of_element_located(TEAMS_CTA))
                team_el = cta.find_element(By.XPATH, "ancestor::*[self::section or self::div][1]")
            except TimeoutException:
                team_el = None
        assert team_el is not None, "Teams block not found"
        assert team_el.is_displayed(), "Teams block is not visible"

        # Life at Insider
        life_el = wait_any_present(LIFE_CANDIDATES)
        assert life_el is not None, "Life at Insider block not found"
        assert life_el.is_displayed(), "Life at Insider block is not visible"

    except AssertionError:
        try:
            take_screenshot(driver, "test_careers_blocks_visible_fail")
        finally:
            raise
