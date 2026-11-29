# 🚀 Proyecto Final: Framework de Automatización de Pruebas E2E en Saucedemo

## 🎯 Propósito del Proyecto
El objetivo de este proyecto es automatizar pruebas de software integrales combinando flujos de interfaz de usuario (**UI**), servicios web (**API**) y pruebas orientadas al comportamiento (**BDD**):
- **Pruebas UI (Frontend):** Automatización de flujos End-to-End en [saucedemo.com](https://www.saucedemo.com) utilizando Selenium WebDriver y Python. Se implementó el patrón de diseño **Page Object Model (POM)** y **Data-Driven Testing (DDT)** mediante archivos externos (`CSV` para login y `JSON` para productos), validando inicio de sesión con múltiples perfiles, catálogo y carrito de compras.
- **Pruebas API ( Backend):** Validación de endpoints REST en *ReqRes* y *JSONPlaceholder* utilizando `requests` y `Faker`. Incluye pruebas parametrizadas de creación de usuarios, validaciones de códigos de estado, cabeceras, esquemas JSON, tipos de datos, tiempos de respuesta y un flujo **E2E de ciclo de vida completo** (`POST`-> `PATCH` -> `DELETE`).
- **Pruebas BDD (Behave + Gherkin):** Escenarios legibles en lenguaje natural (`login.feature` y `cart.feature`) conectados con los Page Objects existentes, hooks globales con captura automática de pantalla ante fallos y ejecución integrada mediante un wrapper en Pytest.



## 💻 Tecnologías Utilizadas
- 🐍 **Python**: Lenguaje de programación principal.
- 🧪 **Pytest**: Framework utilizado para la estructuración, parametrización y ejecución de pruebas mediante marcadores.
- 🥒 **Behave (BDD / Gherkin)**: Ejecución de escenarios orientados al comportamiento integados con Pytest y reportes en JSON.
- 🌐 **Selenium WebDriver**: Automatización y control del navegador web.
- 🔌 **Requests**: Consumo y validación de APIs REST.
- 🎭 **Faker**: Generación dinámica de datos de prueba aleatorios.
- 🏗️ **Page Object Model (POM)**: Patrón de diseño para separar la lógica de los tests de los elementos de la interfaz.
- 📊 **Data-Driven Testing (DDT)**: Ejecución parametrizada consumiendo archivos `CSV` y `JSON`.
- 🐙 **Git y GitHub**: Control de versiones y alojamiento del código fuente.

## ⚙️ Instrucciones de Instalación
1. Clonar el repositorio en la máquina local:
    ```bash
    git clone [https://github.com/aerdna2702/proyecto-final-automation-testing-andrea-cassina.git](https://github.com/aerdna2702/proyecto-final-automation-testing-andrea-cassina.git)
    cd proyecto-final-automation-testing-andrea-cassina
    ```

2. Crear y activar un entorno virtual:
    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

3. Instalar las dependencias del proyecto:
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Ejecución de las Pruebas
Abri la terminal raiz del proyecto (con el entorno virtual activado) y ejecutá el comando según lo que necesites probar:

- **Suite completa (UI + API):**
    ```bash
    pytest -v
    ```

- **Solo pruebas de API:**
    ```bash
    pytest -m api -v
    ```

- **Solo flujo E2E de ciclo de vida (con salida en consola):**
    ```bash
    pytest -m e2e -v -s
    ```

- **Suite BDD completa con Behave:**
    ```bash
    behave
    ```

- **Suite BDD filtrada por tags (`@somoke` o `@regression`):**
    ```bash
    behave -t "@smoke"
    behave -t "@regression"
    ```

- **Suite BDD integrada en Pytest con reporte HTML:**
    ```bash
    pytest tests_behave/ --html=reports/behave_report.html
    ```

- **Generar reporte HTML autocontenido:**
    ```bash
    pytest --html=reports/reporte.html --self-contained-html -v
    ```