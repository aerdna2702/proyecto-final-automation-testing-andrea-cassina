"""
Página de login para automatización de pruebas.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LoginPage:
    """
    Página de login para automatización de pruebas.
    """

    URL = "https://www.saucedemo.com/"

    # LOCATORS (privados y centralizados)
    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        """
        INYECCIÓN DE DEPENDENCIAS
        Recibe la instancia de WebDriver desde conftest.py
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # MÉTODOS DE NAVEGACIÓN Y ACCIÓN
    def abrir(self):
        """Carga la URL de login en el navegador."""
        self.driver.get(self.URL)
        return self

    def completar_usuario(self, usuario):
        """Escribe el nombre de usuario."""
        campo = self.wait.until(EC.visibility_of_element_located(self._USER_INPUT))
        campo.clear()
        campo.send_keys(usuario)
        return self

    def completar_clave(self, clave):
        """Escribe la contraseña."""
        campo = self.driver.find_element(*self._PASS_INPUT)
        campo.clear()
        campo.send_keys(clave)
        return self

    def hacer_clic_login(self):
        """Hace clic en el botón Login."""
        self.driver.find_element(*self._LOGIN_BUTTON).click()
        return self

    def login_completo(self, usuario, clave):
        """Método de convivencia para hacer login completo."""
        self.completar_usuario(usuario)
        self.completar_clave(clave)
        self.hacer_clic_login()
        return self

    # MÉTODOS DE VERIFICACIÓN
    def esta_error_visible(self) -> bool:
        """
        Comprueba si aparece un mensaje de error en la página
        tras un intento de login fallido.
        """
        try:
            self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
            return True
        except TimeoutException:
            return False

    def obtener_mensaje_error(self) -> str:
        """Obtiene el texto del mensaje de error."""
        if self.esta_error_visible():
            return self.driver.find_element(*self._ERROR_MESSAGE).text
        return ""
