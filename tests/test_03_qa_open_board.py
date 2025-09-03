from pages.careers_page import CareersPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_qa_open_board(driver):
    wait = WebDriverWait(driver, 15)

    careers = CareersPage(driver)
    careers.open_qa_page()

    # Close cookie banner if it shows (Decline All)
    try:
        decline = WebDriverWait(driver, 8).until(
            EC.element_to_be_clickable((By.ID, "wt-cli-reject-btn"))
        )
        driver.execute_script("arguments[0].click();", decline)
    except Exception:
        pass

    careers.click_see_all_qa_jobs()

    # Assert the jobs board shell is up 
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span#select2-filter-by-location-container")))
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span#select2-filter-by-department-container")))
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.position-list-item, div.positions-list, div[class*='position-list']")))
    assert "careers" in driver.current_url.lower() or "jobs" in driver.current_url.lower()
