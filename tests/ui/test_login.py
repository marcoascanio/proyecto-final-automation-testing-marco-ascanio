
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_login_exitoso(driver):

    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)

    assert driver.current_url.endswith("/inventory.html")
    assert inventory_page.get_page_title() == "Products"


def test_login_credenciales_invalidas(driver):

    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(
        "usuario_incorrecto",
        "clave_incorrecta"
    )

    mensaje = login_page.get_error_message()

    assert "Username and password do not match" in mensaje
