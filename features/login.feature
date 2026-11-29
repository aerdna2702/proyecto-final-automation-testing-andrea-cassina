@ui @smoke
Feature: Login en SauceDemo
    Como usuario registrado
    Quiero poder autenticarme con credenciales válidas
    Para acceder al inventario de productos


    Background:
        Given el navegador abre la página de Login

    Scenario: Credenciales válidas
        When ingreso usuario "standard_user" y clave "secret_sauce"
        Then la URL contiene "inventory.html"
        And veo el título "Products"

    Scenario Outline: Credenciales inválidas o bloqueadas
        When ingreso usuario "<usuario>" y clave "<clave>"
        Then veo el mensaje de error "<mensaje>"

        Examples:
            | usuario         | clave          | mensaje                           |
            | invalid_user    | wrong_password | Username and password do not match |
            | locked_out_user | secret_sauce   | Sorry, this user has been locked out |
            |                 |                | Username is required              |