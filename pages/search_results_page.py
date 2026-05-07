from selenium.webdriver.support import expected_conditions as ec

from locators.xpaths import RESULTS_GRID, product_link_by_name
from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    def open_product(self, product_name):
        self.wait.until(ec.url_contains("/search"))
        self.wait_present_xpath(RESULTS_GRID)
        self.click_xpath(product_link_by_name(product_name))
