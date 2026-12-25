import pytest

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import BASE_URL
from utils.test_data import USERNAME , PASSWORD


@pytest.fixture
def inventory_page(driver):
    driver.get(BASE_URL)
    login_page = LoginPage(driver)
    login_page.login(USERNAME,PASSWORD)
    return InventoryPage(driver)

@pytest.fixture
def cart_page(driver , inventory_page):
    return CartPage(driver)
    
def test_open_cart_page(driver,cart_page):
    cart_page.click_cart_button()
    assert "cart.html" in driver.current_url
    print("Cart page opens successfully")
    
def test_verify_cart_title(cart_page):
    cart_page.click_cart_button()
    assert cart_page.get_title() == "Your Cart"
    
def test_add_one_product_and_verify(cart_page , inventory_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    assert "Sauce Labs Backpack" in cart_page.get_item_names()
    
def test_verify_product_price(cart_page , inventory_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    assert cart_page.get_item_price() == "$29.99"
    
def test_remove_product(cart_page , inventory_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_remove_backpack()
    assert cart_page.get_item_count() == 0
   
    
def test_verify_cart_badge(cart_page , inventory_page):
    inventory_page.add_backpack()
    assert cart_page.get_cart_badge_count() == "1"
    inventory_page.add_light()
    assert cart_page.get_cart_badge_count() == "2"


def test_continue_shopping(driver, cart_page):
    cart_page.click_cart_button()
    cart_page.click_continue_button()
    assert "inventory.html" in driver.current_url


def test_checkout_navigation(driver, cart_page , inventory_page):
    inventory_page.add_backpack()
    cart_page.click_cart_button()
    cart_page.click_checkout()
    assert "checkout-step-one.html" in driver.current_url
    assert cart_page.get_title() == "Checkout: Your Information"


def test_add_multiple_products(cart_page , inventory_page):
    inventory_page.add_backpack()
    inventory_page.add_light()
    cart_page.click_cart_button()
    names = cart_page.get_item_names()
    assert "Sauce Labs Backpack" in names
    assert "Sauce Labs Bike Light" in names
    assert cart_page.get_item_count() == 2


def test_remove_all_products(cart_page , inventory_page):
    inventory_page.add_backpack()
    inventory_page.add_light()
    cart_page.click_cart_button()
    cart_page.click_remove_backpack()
    cart_page.click_remove_light()
    assert cart_page.get_item_count() == 0
    assert cart_page.get_cart_badge_count() == "0"