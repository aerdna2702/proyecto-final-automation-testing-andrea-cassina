import os
import re
import pathlib
import logging
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

logger = logging.getLogger(__name__)
SCREENS_DIR = pathlib.Path("reports/screens")


def before_all(context):
    """Configura el WebDriver una sola vez antes de toda la suite BDD."""
    SCREENS_DIR.mkdir(parents=True, exist_ok=True)

    chrome_options = Options()
    if os.getenv("CI"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--windows-size=1920,1080")
        chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    service = Service()
    context.driver = WebDriver(service=service, options=chrome_options)
    context.driver.maximize_window()
    context.driver.implicitly_wait(5)
    logger.info("WebDriver iniciado para la suite BDD")


def before_scenario(context, scenario):
    """Limpia cookies y almacenamiento local para aislar cada escenario."""
    context.driver.delete_all_cookies()
    if context.driver.current_url.startswith("http"):
        context.driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")


def after_step(context, step):
    """Captura screenshot automático en reports/screens/ si un step falla."""
    if step.status == "failed" and hasattr(context, "driver"):
        nombre_escenario = re.sub(r"[^a-zA-Z0-9_-]", "_", context.scenario.name)
        nombre_step = re.sub(r"[^a-zA-Z0-9_-]", "_", step.name)[:40]
        ruta = SCREENS_DIR / f"behave_fail_{nombre_escenario}_{nombre_step}.png"

        context.driver.save_screenshot(str(ruta))
        logger.error(f"Step fallido: '{step.name}'. Captura guardada en: {ruta}")


def after_all(context):
    """Cierra el WebDriver y libera recursos al finalizar."""
    if hasattr(context, "driver"):
        context.driver.quit()
        logger.info("WebDriver cerrado correctamente")