from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class HomePage:
    URL = "https://useinsider.com/"
    COMPANY_MENU = (By.XPATH, "//a[contains(text(),'Company')]")
    CAREERS_LINK = (By.XPATH, "//a[contains(text(),'Careers')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self.COMPANY_MENU))

    def go_to_careers(self):
        company = self.wait.until(EC.presence_of_element_located(self.COMPANY_MENU))
        ActionChains(self.driver).move_to_element(company).perform()
        careers = self.wait.until(EC.element_to_be_clickable(self.CAREERS_LINK))
        careers.click()
        self.wait.until(EC.url_contains("careers"))
