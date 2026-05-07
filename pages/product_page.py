from selenium.webdriver.support import expected_conditions as ec

from locators.xpaths import ADD_TO_CART_BUTTON, CART_ICON
from pages.base_page import BasePage


class ProductPage(BasePage):
    def add_to_cart(self):
        self.click_xpath(ADD_TO_CART_BUTTON)

    def open_cart(self):
        self.click_xpath(CART_ICON)
        self.wait.until(ec.url_contains("/cart"))
