# 🚀 Proyecto de Pre-Entrega: Automatización de Login y Navegación Básica

## 🎯 Propósito del Proyecto
El objetivo de este proyecto es automatizar flujos básicos de navegación web utilizando Selenium WebDriver y Python en el sitio <saucedemo.com>. Se incluyen pruebas de inicio de sesión, navegación del catálogo y validación de la funcionalidad del carrito de compras.

## 💻 Tecnologías Utilizadas
- 🐍 **Python**: Lenguaje de programación principal.
- 🧪 **Pytest**: Framework utilizado para la estructuración y ejecución de las pruebas.
- 🌐 **Selenium WebDriver**: Herramienta para la automatización de la interfaz web.
- 🐙 **Git y GitHub**: Control de versiones y alojamiento del repositorio.

## ⚙️ Instrucciones de Instalación
1. Clonar el repositorio en la máquina local.
2. Crear y activar un entorno virtual.
3. Instalar las dependencias necesarias ejecutando el siguiente comando:
   ``` bash
    pip install pytest selenium pytest-html

## ▶️ Ejecución de las Pruebas
Para correr los tests y generar el reporte en formato HTML, abrí la terminal en la raíz del proyecto y ejecutá:
``` bash
pytest tests/test_saucedemo.py -v --html=reports/reporte.html