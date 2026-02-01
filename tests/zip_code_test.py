from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pages.landing_page import LandingPage
import config
import time


driver = webdriver.Chrome(service=Service())
driver.maximize_window()
driver.get(config.BASE_URL)
landing = LandingPage(driver)
test_results = {}


def test_valid_zip():
    landing.enter_zip(config.VALID_ZIP)
    landing.click_get_estimate()
    time.sleep(1)
    try:
        assert landing.is_next_step_displayed(), "ZIP error not displayed for invalid ZIP"
        test_results["Invalid ZIP"] = "Passed"
    except AssertionError as e:
        test_results["Valid ZIP"] = f"Failed ({e})"

        

def test_invalid_zip():
    landing.enter_zip(config.INVALID_ZIP)
    landing.click_get_estimate()
    time.sleep(1)
    try:
        assert landing.is_zip_error_displayed(), "ZIP error not displayed for invalid ZIP"
        test_results["Invalid ZIP"] = "Passed"
    except AssertionError as e:
        test_results["Invalid ZIP"] = f"Failed ({e})"
        
def test_empty_zip():
    landing.enter_zip(config.EMPTY_ZIP)
    landing.click_get_estimate()
    time.sleep(1)
    try:
        assert landing.is_zip_error_displayed(), "ZIP error not displayed for invalid ZIP"
        test_results["Empty ZIP"] = "Passed"
    except AssertionError as e:
        test_results["Empty ZIP"] = f"Failed ({e})"
        
def test_spaces_digits():
    landing.enter_zip(config.SPACES_DIGITS)
    landing.click_get_estimate()
    time.sleep(1)
    try:
        assert landing.is_zip_error_displayed(), "ZIP error not displayed for invalid ZIP"
        test_results["Spaced_Digits ZIP"] = "Passed"
    except AssertionError as e:
        test_results["Spaces_Digits ZIP"] = f"Failed ({e})"
    
    
def navigate_back(self):
    self.driver.back()  


if __name__ == "__main__":
    test_empty_zip()
    landing.enter_zip("")  
    test_invalid_zip()
    landing.enter_zip("")  
    test_valid_zip()
    # landing.navigate_back() # There is a bug on back navigation
    # test_spaces_digits() # The test won't run because back navigation blocks
    driver.quit()


print("\n--- Test Report ---")
for test, result in test_results.items():
        print(f"{test}: {result}")