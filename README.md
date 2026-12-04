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


## 📂 Estructura de del Proyecto
```text
proyecto-final-automation-testing-andrea-cassina/
├── .github/
│   └── workflows/
│       └── ci.yml                 # Pipeline de CI/CD en GitHub Actions
├── assets/                        # Recursos estáticos para reportes
├── datos/                         # Archivos externos para DDT (CSV / JSON)
├── features/                      # Suite BDD con Behave y Gherkin
│   ├── steps/                     # Step definitions (login_steps.py, cart_steps.py)
│   ├── environment.py             # Hooks globales y capturas ante fallos en BDD
│   ├── login.feature              # Escenarios @smoke de autenticación
│   └── cart.feature               # Escenarios @regression de carrito
├── logs/
│   └── suite.log                  # Registro detallado de ejecución y depuración
├── pages/                         # Clases Page Object Model (LoginPage, InventoryPage, etc.)
├── reports/                       # Reportes HTML, JSON y carpeta screens/ con capturas
├── tests/                         # Pruebas de interfaz de usuario (UI - SauceDemo)
├── tests_api/                     # Pruebas de API REST (ReqRes / JSONPlaceholder)
├── tests_behave/
│   └── test_behave_suite.py       # Wrapper de Pytest para ejecutar Behave por tags
├── utils/                         # Utilidades (lectura de datos, helpers, logger)
├── behave.ini                     # Configuración de Behave
├── conftest.py                    # Fixtures globales, WebDriver y hooks de reporte HTML
├── pytest.ini                     # Configuración de Pytest, markers y logging
└── requirements.txt               # Dependencias del proyecto
```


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

### Ejemplo de captura ante fallo

<img width="782" height="439" alt="test_fallo_captura_pantalla_2026-12-03_22-00-56" src="https://github.com/user-attachments/assets/a99100ad-b1f8-4f1f-9c54-c0dcbfb0fb0e" />


## 📈 Interpretación de los Reportes Generados
Al finalizar la ejecución, el framework genera distintos artefactos para analizar los resultados:

- **Reporte HTML (`reports/report.html` o `reports/behave_report.html`):**
  - **Resumen superior (Summary):** Muestra la cantidad total de pruebas ejecutadas, tiempo total y filtros interactivos para ver solo tests *Passed*, *Failed*, *Skipped* o *Errors*.
  - **Tabla de resultados:** Detalla cada caso de prueba con su estado, columnas personalizadas (`URL`, `Browser`, `Environment`) y duración individual.
  - **Evidencia ante fallos:** Al hacer clic en un test fallido se despliega el detalle del error (*traceback*) junto con la **captura de pantalla incrustada** automáticamente.
- **Reportes BDD en JSON (`reports/behave.json`):** Contienen el resultado estructurado de cada *Feature*, *Scenario* y *Step* ejecutado con Behave.
- **Archivo de Logs (`logs/suite.log`):** Registra cronológicamente cada paso clave de la ejecución (inicio de WebDriver, navegación, peticiones API y errores) con fecha, hora y nivel (`INFO`, `WARNING`, `ERROR`) para facilitar la depuración.
- **Artefactos en GitHub Actions:** En cada *push* o *Pull Request*, el pipeline `CI TalentoLab` guarda automáticamente los reportes HTML y `suite.log` como archivos descargables por 90 días.
