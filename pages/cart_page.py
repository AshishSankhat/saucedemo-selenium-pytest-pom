from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import WAIT_TIME 


class CartPage:
    open_cart = (By.CSS_SELECTOR,"[data-test='shopping-cart-link']")
    cart_title = (By.CSS_SELECTOR,"[data-test='title']")
    cart_badge = (By.CSS_SELECTOR,"[data-test='shopping-cart-badge']")
    cart_items = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    item_name = (By.CSS_SELECTOR,"[data-test='inventory-item-name']")
    item_desc = (By.CSS_SELECTOR,"[data-test='inventory-item-desc']")
    item_price = (By.CSS_SELECTOR,"[data-test='inventory-item-price']")
    remove_backpack = (By.ID,"remove-sauce-labs-backpack")
    remove_light = (By.ID,"remove-sauce-labs-bike-light")
    continue_shopping = (By.ID,"continue-shopping")
    checkout = (By.ID,"checkout")
    
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,WAIT_TIME)
        
    def click_cart_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.open_cart)
        ).click()
        
    def get_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_title)
        ).text

    def get_item_names(self):
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.item_name)
        )
        return [el.text for el in elements]
    
    def get_item_count(self):
        return len(self.driver.find_elements(*self.cart_items))
        
    def get_item_desc(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.item_desc)
        ).text
    
    def get_item_price(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.item_price)
        ).text
        
    def click_remove_backpack(self):
        self.wait.until(
            EC.element_to_be_clickable(self.remove_backpack)
        ).click()
        
    def click_remove_light(self):
        self.wait.until(
            EC.element_to_be_clickable(self.remove_light)
        ).click()
        
    def get_cart_badge_count(self):
        badges = self.driver.find_elements(*self.cart_badge)
        if badges:
            return badges[0].text
        return "0"
    
    def click_continue_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.continue_shopping)
        ).click()
        
    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.checkout)
        ).click()
        
    