@ui @regression
Feature: Carrito de compras en SauceDemo
    Como usuario autenticado
    Quiero agregar productos al Carrito
    Para gestionar mi compra antes del checkout


    Background:
        Given el navegador abre la página de Login
        When ingreso usuario "standard_user" y clave "secret_sauce"
        Then la URL contiene "inventory.html"

    Scenario: Agregar un producto al carrito
        When agrego el producto "Sauce Labs Backpack" al carrito
        Then el contador del carrito muestra "1"

    Scenario: Agregar múltiples productos al carrito
        When agrego el producto "Sauce Labs Backpack" al carrito
        And agrego el producto "Sauce Labs Bike Light" al carrito
        Then el contador del carrito muestra "2"