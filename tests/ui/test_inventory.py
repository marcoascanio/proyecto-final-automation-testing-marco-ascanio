from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def login_to_inventory(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    return InventoryPage(driver)


def test_productos_visibles(driver):

    inventory = login_to_inventory(driver)

    assert inventory.products_are_visible()


def test_menu_visible(driver):

    inventory = login_to_inventory(driver)

    assert inventory.menu_is_visible()


def test_filtro_visible(driver):

    inventory = login_to_inventory(driver)

    assert inventory.filter_is_visible()


def test_agregar_producto_al_carrito(driver):

    inventory = login_to_inventory(driver)

    inventory.add_jacket_to_cart()

    assert inventory.get_cart_count() == "1"

def test_producto_en_el_carrito(driver):
    inventory = login_to_inventory(driver)

    inventory.add_jacket_to_cart()
    inventory.open_cart()

    cart = CartPage(driver)

    assert "Sauce Labs Fleece Jacket" in cart.get_product_names()    
