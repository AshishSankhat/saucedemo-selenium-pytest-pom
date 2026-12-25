from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from utils.config import WAIT_TIME


class InventoryPage:
    title = (By.CSS_SELECTOR, "[data-test='title']")
    inventory_list = (By.CSS_SELECTOR, "[data-test='inventory-list']")
    inventory_items = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    add_backpack_button = (By.ID, "add-to-cart-sauce-labs-backpack")
    add_light_button = (By.ID, "add-to-cart-sauce-labs-bike-light")
    remove_backpack_button = (By.ID, "remove-sauce-labs-backpack")
    cart_badge = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    sort_dropdown = (By.CSS_SELECTOR, "[data-test='product-sort-container']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIME)

    def get_page_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.title)
        ).text

    def is_inventory_list_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.inventory_list)
        ).is_displayed()

    def get_product_names(self):
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.inventory_items)
        )
        return [el.text for el in elements]

    def add_backpack(self):
        self.wait.until(
            EC.element_to_be_clickable(self.add_backpack_button)
        ).click()
        
    def add_light(self):
            self.wait.until(
                EC.element_to_be_clickable(self.add_light_button)
            ).click()

    def get_remove_button_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.remove_backpack_button)
        ).text

    def get_cart_badge_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_badge)
        ).text

        
    def select_sort_option(self, value):
        dropdown = self.wait.until(
        EC.element_to_be_clickable(self.sort_dropdown)
    )
        Select(dropdown).select_by_value(value)


    def get_selected_sort_option(self):
        dropdown = self.wait.until(
        EC.visibility_of_element_located(self.sort_dropdown)
    )
        return Select(dropdown).first_selected_option.get_attribute("value")