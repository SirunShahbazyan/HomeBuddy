from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LandingPage:
    def __init__(self, driver):
        self.driver = driver

        self.zip_input = (By.ID, "zipCode")
        self.get_estimate_btn = (By.CSS_SELECTOR, "[data-submit-btn]")
        self.zip_error_msg = (By.XPATH, "//div[contains(text(),'ZIP Code must be 5 digits')]")
        self.next_step_heading = (By.XPATH, "//h2[contains(text(), 'Select Options')]")

    def enter_zip(self, zip_code):
        field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.zip_input)
        )
        field.clear()
        field.send_keys(zip_code)

    def click_get_estimate(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.get_estimate_btn)
        ).click()

    def is_zip_error_displayed(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.zip_error_msg)
            )
            return True
        except:
            return False

    def is_next_step_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.next_step_heading)
            )
            return True
        except:
            return False
        
    def navigate_back(self):
        self.driver.back()
        time.sleep(10)
