from locators.xpaths import cart_product_by_name
from pages.base_page import BasePage


class CartPage(BasePage):
    def is_product_visible(self, product_name):
        return self.is_present_xpath(cart_product_by_name(product_name))
