from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class JobsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def select_location(self, location_text):
        # Click the location dropdown
        dropdown_container = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "span#select2-filter-by-location-container")
        ))
        time.sleep(5)  
        dropdown_container.click()

        # Wait options load
        time.sleep(2)

        # Wait for dropdown options
        options = self.wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "li.select2-results__option")
        ))

        available = [opt.text.strip() for opt in options]

        # Try to match and click the correct location
        for opt in options:
            if opt.text.strip() == location_text:
                opt.click()
                time.sleep(2)  
                return True

        raise AssertionError(
            f"Could not find location '{location_text}'. Available options: {available}"
        )

    def select_department(self, department_text):
        # Click the department dropdown
        dropdown_container = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "span#select2-filter-by-department-container")
        ))
        time.sleep(5)  
        dropdown_container.click()

        # Wait options load
        time.sleep(2)

        # Wait for dropdown options
        options = self.wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "li.select2-results__option")
        ))

        available = [opt.text.strip() for opt in options]

        # Try to match and click the correct department
        for opt in options:
            if opt.text.strip() == department_text:
                opt.click()
                time.sleep(2)  
                return True

        raise AssertionError(
            f"Could not find department '{department_text}'. Available options: {available}"
        )

    def verify_job_list_present(self):
        """
        Wait for job cards to appear and return the list of elements.
        """
        job_cards = self.wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div.position-list-item")
        ))
        time.sleep(3)  
        return job_cards

    def validate_job_cards(self, expected_position, expected_location):
        """
        Check if each job card contains the correct Position and Location.
        """
        job_cards = self.verify_job_list_present()

        for item in job_cards:
            title = item.find_element(By.CSS_SELECTOR, "p.position-title").text.strip()
            location = item.find_element(By.CSS_SELECTOR, "div.position-location").text.strip()

            assert expected_position in title, f"Unexpected job title: {title}"
            assert expected_location in location, f"Unexpected job location: {location}"

        return True
