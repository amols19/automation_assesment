import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    web_driver = webdriver.Chrome(options=options)
    web_driver.implicitly_wait(0)

    yield web_driver
    web_driver.quit()
