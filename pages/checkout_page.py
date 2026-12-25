from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import WAIT_TIME


class CheckoutPage:
    title = (By.CSS_SELECTOR,"[data-test='title']")
    firstname = (By.ID,"first-name")
    lastname = (By.ID,"last-name")
    postal_code = (By.ID,"postal-code")
    continue_button = (By.ID,"continue")
    payment_info = (By.CSS_SELECTOR,"[data-test='payment-info-value']")
    shipping_info = (By.CSS_SELECTOR,"[data-test='shipping-info-value']")
    item_total = (By.CSS_SELECTOR,"[data-test='subtotal-label']")
    tax = (By.CSS_SELECTOR,"[data-test='tax-label']")
    total = (By.CSS_SELECTOR,"[data-test='total-label']")
    finish = (By.ID,"finish")
    back_home = (By.ID,"back-to-products")
    error_message = (By.CSS_SELECTOR,"[data-test='error']")
    
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,WAIT_TIME)
        
    def get_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.title)
        ).text
    
    def enter_firstname(self,firstname):
        self.wait.until(
            EC.visibility_of_element_located(self.firstname)
        ).send_keys(firstname)
        
    def enter_lastname(self,lastname):
        self.wait.until(
            EC.visibility_of_element_located(self.lastname)
        ).send_keys(lastname)
        
    def enter_postal_code(self,postal_code):
        self.wait.until(
            EC.visibility_of_element_located(self.postal_code)
        ).send_keys(postal_code)
        
    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_message)
        ).text
        
    def click_continue(self):
        self.wait.until(
            EC.element_to_be_clickable(self.continue_button)
        ).click()
        
    def get_payment_info(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.payment_info)
        ).text
        
    def get_shipping_info(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.shipping_info)
        ).text
    
    def get_item_total(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.item_total)
        ).text
        
    def get_tax(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.tax)
        ).text
        
    def get_total(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.total)
        ).text
        
    def click_finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.finish)
        ).click()
        
    def click_back_home(self):
        self.wait.until(
            EC.element_to_be_clickable(self.back_home)
        ).click()
        
    def checkout(self,firstname,lastname,postal_code):
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        self.enter_postal_code(postal_code)
        self.click_continue()