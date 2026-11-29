"""
Archivo de configuración para pytest.
"""

import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    """Fixture que proporciona un WebDriver configurado"""
    chrome_options = Options()
    # chrome_options.add_argument("--headless") # Para CI/CD
    chrome_options.add_argument("--no-sandbox") # Para entornos de contenedores
    chrome_options.add_argument("--disable-dev-shm-usage") # Para entornos de contenedores
   # chrome_options.add_argument("--incognito")
    chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
    }) # Desactivar el gestor de contraseñas para evitar pop-ups

    service = Service()
    driver = WebDriver(service=service, options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(5)

    yield driver

    driver.quit()
