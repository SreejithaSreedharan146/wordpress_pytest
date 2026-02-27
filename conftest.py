"""
conftest.py - Pytest fixtures
Branch: CapstoneProject_5
"""

import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="session")
def base_url():
    return "https://wordpress.org/"


@pytest.fixture(scope="function")
def driver(base_url):
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=chrome_options)
    browser.maximize_window()
    browser.implicitly_wait(10)
    browser.get(base_url)

    yield browser

    time.sleep(3)     # wait 3 seconds so results are visible before closing
    browser.quit()