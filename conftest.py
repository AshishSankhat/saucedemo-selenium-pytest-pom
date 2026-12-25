import pytest

from selenium import webdriver
from utils.config import BROWSER


@pytest.fixture
def driver():
    if BROWSER == "chrome":
        driver = webdriver.Chrome()
        
    elif BROWSER == "firefox":
        driver = webdriver.Firefox()
        
    else:
        raise ValueError("unsupported Browser.")
    
    try:
        driver.maximize_window()
        yield driver
    
    finally:
        driver.quit()