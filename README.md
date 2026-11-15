# 🚀 Proyecto Final: Framework de Automatización de Pruebas E2E en Saucedemo

## 🎯 Propósito del Proyecto
El objetivo de este proyecto es automatizar flujos básicos de pruebas End-to-End (E2E)
utilizando Selenium WebDriver y Python en el sitio [saucedemo.com](https://www.saucedemo.com).
Se implementó una arquitectura de diseño **Page Object Model (POM)** y metodologías de **Data-Driven Testing (DDT)**, parametrizando las pruebas mediante archivos externos.
Se incluyen pruebas de inicio de sesión con múltiples perfiles, navegación del catálogo y validación dinámica de la funcionalidad del carrito de compras.

## 💻 Tecnologías Utilizadas
- 🐍 **Python**: Lenguaje de programación principal.
- 🧪 **Pytest**: Framework utilizado para la estructuración y ejecución de las pruebas.
- 🌐 **Selenium WebDriver**: Herramienta para la automatización y control del navegador.
- 🏗️ **Page Object Model (POM)**: Patrón de diseño para separar la lógica de las pruebas de la representación de la interfaz web.
- 📊 **Data-Driven Testing**: Parametrización masiva de datos consumiendo archivos 'CSV' (login), 'JSON' (productos).
- 🐙 **Git y GitHub**: Control de versiones y alojamiento del código fuente.

## ⚙️ Instrucciones de Instalación
1. Clonar el repositorio en la máquina local.
``` bash
git clone https://github.com/aerdna2702/proyecto-final-automation-testing-andrea-cassina.git

2. Crear y activar un entorno virtual.
Bash
python -m venv .venv
.venv\Scripts\activate

3. Instalar las dependencias necesarias ejecutando el siguiente comando:
Bash
pip install -r requirements.txt

## ▶️ Ejecución de las Pruebas
Para correr los tests y generar el reporte en formato HTML, abrí la terminal en la raíz del proyecto y ejecutá:
``` bash
pytest tests/test_saucedemo.py -v --html=reports/reporte.html
