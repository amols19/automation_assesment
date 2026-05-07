from selenium.webdriver.common.keys import Keys

from locators.xpaths import (
    HEADER_SEARCH_ICON,
    PASSWORD_ENTER_BUTTON,
    PASSWORD_INPUT,
    SEARCH_INPUT,
    SEARCH_MODAL,
)
from pages.base_page import BasePage


class HomePage(BasePage):
    def unlock_store_if_needed(self, store_password):
        if not self.is_present_xpath(PASSWORD_INPUT):
            return

        if not store_password:
            raise ValueError(
                "Store is password-protected. Set SHOP_PASSWORD environment variable."
            )

        self.type_xpath(PASSWORD_INPUT, store_password)
        self.click_xpath(PASSWORD_ENTER_BUTTON)

    def open_search_modal(self):
        self.click_xpath(HEADER_SEARCH_ICON)
        self.wait_visible_xpath(SEARCH_MODAL)

    def search_product(self, product_name):
        search_input = self.wait_visible_xpath(SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(product_name)
        search_input.send_keys(Keys.ENTER)
