"""
Página del inventario.
"""
import importlib
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    """Página de inventario de productos."""
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        """Obtiene el título de la página de inventario."""
        return self.driver.find_element(*self._TITLE).text

    def obtener_productos(self):
        """Obtiene la lista de productos disponibles."""
        return self.driver.find_elements(*self._PRODUCTS)

    def agregar_primer_producto(self):
        """Añade el primer producto disponible al carrito."""
        primer_boton = self.driver.find_elements(*self._ADD_BUTTONS) [0]
        primer_boton.click()
        return self

    def agregar_producto_por_nombre(self, nombre_producto):
        """Añade un producto al carrito por su nombre."""
        productos = self.driver.find_elements(*self._PRODUCTS)
        for producto in productos:
            nombre = producto.find_element(By.CLASS_NAME, "inventory_item_name").text
            if nombre == nombre_producto:
                boton_agregar = producto.find_element(By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
                boton_agregar.click()

                # Esperar a que el contador del carrito se actualice
                self.wait.until(EC.presence_of_element_located(self._CART_BADGE))

                return self
        raise ValueError(f"Producto '{nombre_producto}' no encontrado en el inventario.")

    def obtener_contador_carrito(self):
        """Obtiene el número de productos en el carrito."""
        try:
            badge = self.driver.find_element(*self._CART_BADGE)
            return int (badge.text)
        except:
            return 0

    def ir_al_carrito(self):
        """Navega a la página del carrito."""
        self.driver.find_element(*self._CART_LINK).click()
        cart_page_module = importlib.import_module("pages.cart_page")
        return cart_page_module.CartPage(self.driver)

    def hacer_logout(self):
        """Cierra la sesión del usuario."""
        self.driver.find_element(*self._MENU_BUTTON).click()
        logout_link = self.wait.until(
            EC.element_to_be_clickable(self._LOGOUT_LINK)
        )
        logout_link.click()
        login_page_module = importlib.import_module("pages.login_page")
        return login_page_module.LoginPage(self.driver)
