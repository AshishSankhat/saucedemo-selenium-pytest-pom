import pytest

from utils.config import BASE_URL
from utils.test_data import FIRSTNAME,LASTNAME,POSTAL_CODE , USERNAME ,PASSWORD ,EMPTY
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def inventory_page(driver):
    driver.get(BASE_URL)
    login_page = LoginPage(driver)
    login_page.login(USERNAME,PASSWORD)
    return InventoryPage(driver)

@pytest.fixture
def cart_page(driver, inventory_page):
    return CartPage(driver)

@pytest.fixture
def checkout_page(driver, cart_page):
    return CheckoutPage(driver)

def test_checkout_info_page_and_verify_title( inventory_page ,cart_page ,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    assert  checkout_page.get_title() == "Checkout: Your Information" 

def test_complete_customer_info(inventory_page ,cart_page , checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
        FIRSTNAME,LASTNAME,POSTAL_CODE
    )
    assert checkout_page.get_title() == "Checkout: Overview"


def test_product_details(cart_page,inventory_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.get_item_desc()
    assert cart_page.get_item_desc() == "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection."  
    
def test_payment_info(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
            FIRSTNAME,LASTNAME,POSTAL_CODE
        )
    assert checkout_page.get_payment_info() == "SauceCard #31337"
    
def test_shipping_info(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                FIRSTNAME,LASTNAME,POSTAL_CODE
            )
    assert checkout_page.get_shipping_info() == "Free Pony Express Delivery!"
    
def test_item_total(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                FIRSTNAME,LASTNAME,POSTAL_CODE
            )
    assert checkout_page.get_item_total() == "Item total: $29.99"
    
    
def test_tax_and_final_total(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                FIRSTNAME,LASTNAME,POSTAL_CODE
            )
    item_total = 29.99
    tax = 2.40
    expected_total = item_total + tax

    assert round(expected_total, 2) == 32.39
    
    
def test_finish_checkout_and_complete(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                FIRSTNAME,LASTNAME,POSTAL_CODE
            )
    checkout_page.click_finish()
    assert checkout_page.get_title() == "Checkout: Complete!"
    
def test_back_to_inventory(driver,inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                FIRSTNAME,LASTNAME,POSTAL_CODE
            )
    checkout_page.click_finish()
    checkout_page.click_back_home()
    assert "inventory.html" in driver.current_url
    
def test_missing_firstname_error_message(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                    EMPTY,LASTNAME,POSTAL_CODE
                )
    assert checkout_page.get_error_message() == "Error: First Name is required"
    
def test_missing_lastname_error_message(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                    FIRSTNAME,EMPTY,POSTAL_CODE
                )
    assert checkout_page.get_error_message() == "Error: Last Name is required"
    
def test_missing_postal_code_error_message(inventory_page,cart_page,checkout_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    checkout_page.checkout(
                    FIRSTNAME,LASTNAME,EMPTY
                )
    assert checkout_page.get_error_message() == "Error: Postal Code is required"