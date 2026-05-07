# Common locators
HEADER_SEARCH_ICON = "//summary[contains(@class,'header__icon--search')]"
SEARCH_MODAL = "//div[contains(@class,'search-modal')]"
SEARCH_INPUT = "//input[@id='Search-In-Modal']"
PASSWORD_INPUT = "//input[@id='password']"
PASSWORD_ENTER_BUTTON = "//button[@type='submit' and normalize-space()='Enter']"
CART_ICON = "//a[contains(@href,'/cart')]"

# Search page locators
RESULTS_GRID = "//div[@id='product-grid']"

# Product page locators
ADD_TO_CART_BUTTON = "//button[@name='add']//span[normalize-space()='Add to cart']/.."


def product_link_by_name(product_name):
    return f"//div[@id='product-grid']//a[normalize-space()='{product_name}']"


def cart_product_by_name(product_name):
    return f"//*[normalize-space()='{product_name}']"
