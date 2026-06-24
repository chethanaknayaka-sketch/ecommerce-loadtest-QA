"""
Pytest configuration for Selenium tests
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    """Initialize WebDriver before each test"""
    chrome_options = Options()
    # Uncomment next line to run in headless mode (no browser window)
    # chrome_options.add_argument("--headless")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    
    yield driver  # This is where the test runs
    
    driver.quit()  # Close browser after test