import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_csv_login

# Cargar datos del archivo CSV
CASOS_LOGIN = leer_csv_login('datos/login.csv')

@pytest.mark.parametrize("usuario, clave, debe_funcionar, descripcion", CASOS_LOGIN)

def test_login_desde_csv(driver, usuario, clave, debe_funcionar, descripcion):
    login = LoginPage(driver)
    login.abrir()
    login.completar_usuario(usuario)
    login.completar_clave(clave)
    login.hacer_clic_login()

    if debe_funcionar:
        assert "inventory.html" in driver.current_url
    else:
        assert login.obtener_mensaje_error()

