from pages.careers_page import CareersPage
from pages.jobs_page import JobsPage
from tests.constants import LOCATION, POSITION_CONTAINS, DEPARTMENT
from utils.screenshot import take_screenshot
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_qa_filters_list_presence(driver):
    try:
        # Open QA careers page
        careers = CareersPage(driver)
        careers.open_qa_page()

        # Close cookie banner by clicking "Decline All"
        try:
            decline_all_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "wt-cli-reject-btn"))
            )
            driver.execute_script("arguments[0].click();", decline_all_btn)
            time.sleep(1)
        except:
            pass

        # Click "See All QA Jobs"
        careers.click_see_all_qa_jobs()

        # Apply filters (Location then Department)
        jobs = JobsPage(driver)

        # Scroll to Location dropdown then select
        location_dropdown = driver.find_element("css selector", "span#select2-filter-by-location-container")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", location_dropdown)
        time.sleep(15)  
        jobs.select_location(location_text=LOCATION)

        # Scroll to Department dropdown then select
        department_dropdown = driver.find_element("css selector", "span#select2-filter-by-department-container")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", department_dropdown)
        time.sleep(15)  
        jobs.select_department(department_text=DEPARTMENT)

        # Wait for job cards and assert presence
        job_cards = jobs.verify_job_list_present()
        assert len(job_cards) > 0, "No jobs found after applying filters"

        # Validate each job card title 
        for job in job_cards:
            title = job.find_element("css selector", "p.position-title").text.strip()
            assert POSITION_CONTAINS in title, f"Unexpected job title: {title}"

        # Scroll to and click first "View Role" button
        view_role_button = job_cards[0].find_element("css selector", "a[class*='btn']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", view_role_button)
        time.sleep(3)

        try:
            view_role_button.click()
        except:
            driver.execute_script("arguments[0].click();", view_role_button)

        #  Switch tab and validate Lever redirection
        time.sleep(3)
        windows = driver.window_handles
        if len(windows) > 1:
            driver.switch_to.window(windows[-1])

        current_url = driver.current_url
        assert "lever.co" in current_url, f"Not redirected to Lever: {current_url}"

        time.sleep(3)  

    except AssertionError as e:
        take_screenshot(driver, "test_qa_filters_list_presence_fail")
        raise e
