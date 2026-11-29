import logging
from behave import given, when, then, use_step_matcher

from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


@given("el navegador abre la página de Login")
def step_open_login(context):
    """Abre la página de login usando nuestro Page Object."""
    logger.info("Abriendo la página de login")
    context.login_page = LoginPage(context.driver)
    context.login_page.abrir()


use_step_matcher("re")


@when('ingreso usuario "(?P<username>.*)" y clave "(?P<password>.*)"')
def step_login(context, username, password):
    """Realiza el proceso de login."""
    logger.info(f"Ingresando credenciales para usuario: '{username}'")
    context.login_page.login_completo(username, password)


use_step_matcher("parse")



@then('la URL contiene "{texto}"')
def step_verify_url(context, texto):
    """Verifica que la URL actual contiene el texto esperado."""
    logger.info(f"Verificando que la URL contenga '{texto}'")
    assert texto in context.driver.current_url, (f"URL actual: {context.driver.current_url}")

@then('veo el mensaje de error "{mensaje}"')
def step_verify_error(context, mensaje):
    """Verifica que se muestra el mensaje de error esperado."""
    logger.info(f"Validando mensaje de error: '{mensaje}'")
    assert context.login_page.esta_error_visible(), "No se mostró ningún mensaje de error"
    error_actual = context.login_page.obtener_mensaje_error()
    assert mensaje in error_actual, f"Esperado: '{mensaje}' | Obtenido: '{error_actual}'"