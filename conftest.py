"""
Archivo de configuración para pytest.
"""

import pathlib
import pytest
import pytest_html
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


# Carpeta donde guardamos las capturas
target = pathlib.Path("reports/screens")
target.mkdir(parents=True, exist_ok=True)


def pytest_html_report_title(report):
    """Define el título personalizado del reporte HTML."""
    report.title = "TalentoLab - Resumen de ejecución"

def pytest_metadata(metadata):
    """Agrega metadata de autor y proyecto al reporte."""
    metadata["Autor"] = "Andrea CASSINA"
    metadata["Proyecto"] = "TalentoLab - Suite UI + API"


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


def pytest_html_results_table_header(cells):
    """Añade una columna 'URL' justo después de 'Test ID'"""
    cells.insert(2, "URL")
    cells.insert(3, "Browser")
    cells.insert(4, "Environment")

def pytest_html_results_table_row(report, cells):
    """Rellena la columna con la URL almacenada en el atributo 'page_url."""
    cells.insert(2, getattr(report, 'page_url', '-'))
    cells.insert(3, getattr(report, 'browser_name', '-'))
    cells.insert(4, getattr(report, 'environment', '-'))


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda la URL, saca captura en disco y la adjunta al reporte sin falla un test UI"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            file_name = target / f"{item.name}.png"
            driver.save_screenshot(str(file_name))

            if hasattr(report, 'extra'):
                report.extra.append({
                                    'name': 'screenshot',
                                    'format': 'image',
                                    'content': str(file_name)
                                    })