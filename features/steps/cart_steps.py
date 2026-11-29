import logging
from behave import when, then
from pages.inventory_page import InventoryPage

logger = logging.getLogger(__name__)


@then('veo el título "{titulo}"')
def step_verify_title(context, titulo):
    """Verifica el título visible en la página de inventario."""
    context.inventory_page = InventoryPage(context.driver)
    titulo_actual = context.inventory_page.obtener_titulo()
    logger.info(f"Verificando título esperado '{titulo}' vs actual '{titulo_actual}'")
    assert titulo_actual == titulo, f"Esperado: '{titulo}' | Obtenido: '{titulo_actual}'"


@when('agrego el producto "{nombre_producto}" al carrito')
def step_add_product(context, nombre_producto):
    """Agrega un producto específico al carrito usando InventoryPage."""
    logger.info(f"Agregando producto al carrito: '{nombre_producto}'")
    context.inventory_page = InventoryPage(context.driver)
    context.inventory_page.agregar_producto_por_nombre(nombre_producto)


@then('el contador del carrito muestra "{cantidad}"')
def step_verify_cart_count(context, cantidad):
    """Verifica que el badge del carrito muestre la cantidad esperada."""
    contador_actual = context.inventory_page.obtener_contador_carrito()
    logger.info(f"Verificando contador del carrito: esperado {cantidad}, actual {contador_actual}")
    assert contador_actual == int(cantidad), f"Esperado: {cantidad} | Obtenido: {contador_actual}"