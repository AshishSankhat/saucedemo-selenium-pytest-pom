import pytest
import json

from pages.login_page import LoginPage
from utils.config import BASE_URL

with open("test_data/login_data.json","r") as file:
    login_data = json.load(file)
    

@pytest.mark.parametrize("test_data",login_data)
def test_login(driver,test_data):
    driver.get(BASE_URL)
    
    login_page = LoginPage(driver)
    login_page.login(
        test_data["username"],
        test_data["password"]
    )

    expected = test_data["expected"]
    
    if expected == "success":
        assert "inventory.html" in driver.current_url
        
    elif expected =="failure":
        assert "Username and password do not match any user in this service" in login_page.get_error_message()
        
    elif expected == "empty":
        assert "Username is required" in login_page.get_error_message()
    
    else:
        pytest.fail(f"Unknown expected result: {expected}")