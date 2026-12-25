from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import WAIT_TIME

class LoginPage():
    username = (By.ID,"user-name")
    password = (By.ID,"password")
    login_button = (By.ID,"login-button")
    error_message = (By.CSS_SELECTOR,"[data-test='error']")
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,WAIT_TIME)
        
    def enter_username(self,username):
        self.wait.until(
            EC.visibility_of_element_located(self.username)
        ).send_keys(username)
        
    def enter_password(self,password):
        self.wait.until(
            EC.visibility_of_element_located(self.password)
        ).send_keys(password)
    
    def click_login_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()
        
    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_message)
        ).text
        
    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()