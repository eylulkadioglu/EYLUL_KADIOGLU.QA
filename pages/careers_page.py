from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CareersPage:
    def __init__(self, driver):
        self.driver = driver

    def open_qa_page(self):
        self.driver.get("https://useinsider.com/careers/quality-assurance/")

    def click_see_all_qa_jobs(self):
        # Scroll down to bring button into view
        see_all_jobs_btn = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "a[href*='open-positions'][class*='btn']")
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", see_all_jobs_btn)

        try:
            see_all_jobs_btn.click()
        except:
            self.driver.execute_script("arguments[0].click();", see_all_jobs_btn)
