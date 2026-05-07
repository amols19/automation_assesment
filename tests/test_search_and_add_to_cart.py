from config.test_data import BASE_URL, PRODUCT_NAME, STORE_PASSWORD
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_results_page import SearchResultsPage


def test_search_product_and_add_to_cart(driver):
    home_page = HomePage(driver)
    results_page = SearchResultsPage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    home_page.open(BASE_URL)
    home_page.unlock_store_if_needed(STORE_PASSWORD)
    home_page.open_search_modal()
    home_page.search_product(PRODUCT_NAME)

    results_page.open_product(PRODUCT_NAME)
    product_page.add_to_cart()
    product_page.open_cart()

    assert cart_page.is_product_visible(PRODUCT_NAME), (
        f"Expected product '{PRODUCT_NAME}' was not found in cart."
    )
