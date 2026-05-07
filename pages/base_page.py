from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from config.test_data import DEFAULT_TIMEOUT_SECONDS


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT_SECONDS)

    def open(self, url):
        self.driver.get(url)

    def click_xpath(self, xpath):
        element = self.wait.until(ec.element_to_be_clickable((By.XPATH, xpath)))
        element.click()

    def type_xpath(self, xpath, value):
        element = self.wait.until(ec.visibility_of_element_located((By.XPATH, xpath)))
        element.clear()
        element.send_keys(value)

    def wait_visible_xpath(self, xpath: str):
        return self.wait.until(ec.visibility_of_element_located((By.XPATH, xpath)))

    def wait_present_xpath(self, xpath: str):
        return self.wait.until(ec.presence_of_element_located((By.XPATH, xpath)))

    def is_present_xpath(self, xpath):
        return len(self.driver.find_elements(By.XPATH, xpath)) > 0
