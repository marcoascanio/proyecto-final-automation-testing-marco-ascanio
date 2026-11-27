
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import leer_usuarios_csv


CASOS_LOGIN = leer_usuarios_csv()


@pytest.mark.parametrize(
    "usuario, clave, resultado_esperado",
    [
        (
            caso["usuario"],
            caso["clave"],
            caso["resultado_esperado"]
        )
        for caso in CASOS_LOGIN
    ]
)
def test_login_parametrizado(driver, usuario, clave, resultado_esperado):

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(usuario, clave)

    if resultado_esperado == "exitoso":
        inventory_page = InventoryPage(driver)
        assert driver.current_url.endswith("/inventory.html")
        assert inventory_page.get_page_title() == "Products"

    elif resultado_esperado == "bloqueado":
        mensaje = login_page.get_error_message()
        assert "Sorry, this user has been locked out" in mensaje

    else:
        mensaje = login_page.get_error_message()
        assert "Username and password do not match" in mensaje

