import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import BASE_URL
from utils.test_data import USERNAME,PASSWORD


@pytest.fixture
def inventory_page(driver):
    driver.get(BASE_URL)
    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)
    return InventoryPage(driver)


def test_inventory_page_loads(driver, inventory_page):
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_page_title() == "Products"


def test_product_list_displayed(inventory_page):
    assert inventory_page.is_inventory_list_displayed()


def test_product_names(inventory_page):
    names = inventory_page.get_product_names()
    assert len(names) > 0
    assert "Sauce Labs Backpack" in names


def test_add_product_to_cart(inventory_page):
    inventory_page.add_backpack()
    assert inventory_page.get_remove_button_text() == "Remove"


def test_cart_badge_quantity(inventory_page):
    inventory_page.add_backpack()
    assert inventory_page.get_cart_badge_count() == "1"

    
def test_product_sorting_z_to_a(inventory_page):
    inventory_page.select_sort_option("za")

    names = inventory_page.get_product_names()

    assert inventory_page.get_selected_sort_option() == "za"
    assert names == sorted(names, reverse=True)