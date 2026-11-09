import pytest # Librería para ejecutar pruebas
from selenium import webdriver # Librería para controlar navegadores
from selenium.webdriver.chrome.service import Service # Librería para manejar el servicio de ChromeDriver
from webdriver_manager.chrome import ChromeDriverManager # Librería para manejar la instalación de ChromeDriver
from selenium.webdriver.common.by import By # Librería para localizar elementos en la página

@pytest.fixture(scope="module") # Decorador para indicar que la función es un fixture de pytest
def driver():
    # Configuración del navegador Chrome
    service = Service(ChromeDriverManager().install()) # Instalar y configurar ChromeDriver
    driver = webdriver.Chrome(service=service) # Abrir ventana de Chrome vacía

    yield driver # Devolver la instancia del navegador para usarla en las pruebas

    driver.quit() # Cerrar el navegador al finalizar la prueba

def test_01_login(driver):
    driver.get("https://www.saucedemo.com/") # Abrir la página de prueba

    driver.find_element(By.ID, "user-name").send_keys("standard_user") # Ingresar el nombre de usuario
    driver.find_element(By.ID, "password").send_keys("secret_sauce") # Ingresar la contraseña
    driver.find_element(By.ID, "login-button").click() # Hacer click en el botón de login
    
    assert "/inventory.html" in driver.current_url, "Error: No se pudo iniciar sesión" # Validar que la URL contenga '/inventory.html'


def test_02_verificar_titulo_pagina(driver):
    titulo_pagina = driver.title
    assert titulo_pagina == "Swag Labs", "Error: El título de la página no es el esperado"


def test_03_verificar_titulo_seccion(driver):
    titulo_seccion = driver.find_element(By.CSS_SELECTOR, 'div.header_secondary_container .title').text
    
    assert titulo_seccion == "Products", "Error: El título de la sección no es el esperado"


def test_04_validar_elementos_interfaz(driver):
    # Validar menú hamburguesa
    menu_hamburguesa = driver.find_element(By.ID, 'menu_button_container') # Buscar elemento que tenga id 'menu_button_container'
    
    assert menu_hamburguesa.is_displayed(), "Error: El menú hamburguesa no es visible" # Validar que el menú hamburguesa sea visible

    # Validar filtros de ordenamiento
    filtro_ordenamiento = driver.find_element(By.CLASS_NAME, 'select_container') # Buscar elemento que tenga clase 'select_container'
    
    assert filtro_ordenamiento.is_displayed(), "Error: El filtro de ordenamiento no es visible" # Validar que el filtro de ordenamiento sea visible

    # Validar ícono del carrito de compras
    carrito_compras = driver.find_element(By.ID, 'shopping_cart_container') # Buscar elemento que tenga id 'shopping_cart_container'
    
    assert carrito_compras.is_displayed(), "Error: El carrito de compras no es visible" # Validar que el carrito de compras sea visible
    

def test_05_contar_productos_visibles(driver):
    productos_visibles = driver.find_elements(By.CLASS_NAME, 'inventory_item') # Buscar elementos que tengan clase 'inventory_item'
    
    assert len(productos_visibles) > 0, "Error: No se encontraron productos visibles" # Validar que haya productos visibles


def test_06_agregar_producto_carrito(driver):
    driver.find_element(By.CLASS_NAME, 'btn_inventory').click() # Hacer click en el botón de añadir al carrito del primer producto
    print("Producto agregado al carrito OK")

   
def test_07_confirmar_carrito(driver):
    badge = driver.find_element(By.CLASS_NAME, 'shopping_cart_badge').text # Buscar el elemento que tenga clase 'shopping_cart_badge'
    assert badge == "1", "Error: El badge del carrito no muestra 1 producto" # Validar que el badge muestre 1 producto