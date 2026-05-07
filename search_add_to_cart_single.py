import os

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://adnabu-store-assignment1.myshopify.com/"
PRODUCT_NAME = "The Videographer Snowboard"
STORE_PASSWORD = os.getenv("SHOP_PASSWORD", "")
TIMEOUT = 20

HEADER_SEARCH_ICON = "//summary[contains(@class,'header__icon--search')]"
SEARCH_MODAL = "//div[contains(@class,'search-modal')]"
SEARCH_INPUT = "//input[@id='Search-In-Modal']"
PASSWORD_INPUT = "//input[@id='password']"
PASSWORD_ENTER_BUTTON = "//button[@type='submit' and normalize-space()='Enter']"
RESULTS_GRID = "//div[@id='product-grid']"
ADD_TO_CART_BUTTON = "//button[@name='add']//span[normalize-space()='Add to cart']/.."
CART_ICON = "//a[contains(@href,'/cart')]"


def product_link_by_name(product_name):
    return (
        "//div[@id='product-grid']//h3[contains(@class,'card__heading')]"
        f"//a[contains(@id,'CardLink--') and normalize-space()='{product_name}']"
    )


def cart_product_by_name(product_name):
    return f"//*[normalize-space()='{product_name}']"


def run_search_and_add_to_cart():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, TIMEOUT)

    try:
        driver.get(BASE_URL)

        # Handle password gate if store is protected.
        password_fields = driver.find_elements(By.XPATH, PASSWORD_INPUT)
        if password_fields:
            if not STORE_PASSWORD:
                raise ValueError(
                    "Store is password-protected. Set SHOP_PASSWORD environment variable."
                )
            wait.until(ec.visibility_of_element_located((By.XPATH, PASSWORD_INPUT))).send_keys(
                STORE_PASSWORD
            )
            wait.until(
                ec.element_to_be_clickable((By.XPATH, PASSWORD_ENTER_BUTTON))
            ).click()

        wait.until(ec.element_to_be_clickable((By.XPATH, HEADER_SEARCH_ICON))).click()
        wait.until(ec.visibility_of_element_located((By.XPATH, SEARCH_MODAL)))

        search_input = wait.until(ec.visibility_of_element_located((By.XPATH, SEARCH_INPUT)))
        search_input.clear()
        search_input.send_keys(PRODUCT_NAME)
        search_input.send_keys(Keys.ENTER)

        wait.until(ec.url_contains("/search"))
        wait.until(ec.presence_of_element_located((By.XPATH, RESULTS_GRID)))
        wait.until(
            ec.element_to_be_clickable(
                (By.XPATH, product_link_by_name(PRODUCT_NAME))
            )
        ).click()

        wait.until(ec.element_to_be_clickable((By.XPATH, ADD_TO_CART_BUTTON))).click()
        wait.until(ec.element_to_be_clickable((By.XPATH, CART_ICON))).click()

        try:
            WebDriverWait(driver, 5).until(ec.url_contains("/cart"))
        except TimeoutException:
            base_domain = BASE_URL.rstrip("/")
            driver.get(f"{base_domain}/cart")
            wait.until(ec.url_contains("/cart"))

        wait.until(
            ec.presence_of_element_located(
                (By.XPATH, cart_product_by_name(PRODUCT_NAME))
            )
        )
        print(f"PASS: '{PRODUCT_NAME}' was added to cart successfully.")

    finally:
        driver.quit()


if __name__ == "__main__":
    run_search_and_add_to_cart()
