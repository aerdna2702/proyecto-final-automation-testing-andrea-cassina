"""
Módulo con utilidades para leer archivos de datos
CSV y JSON para pruebas automatizadas.
"""
import csv
import json
import pathlib

def leer_csv_login(ruta_archivo):
    """
    Lee el archivos CSV de credenciales de login
    Retoma lista de tuplas para pytest.markparametrize
    """
    datos = []
    ruta = pathlib.Path(ruta_archivo)

    with open(ruta, newline ='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            # Convertir string 'True'/'False' a booleano
            debe_funcionar = fila['debe_funcionar'].lower() == 'true'
            datos.append((fila['usuario'], fila['clave'], debe_funcionar, fila['descripcion']))

    return datos



def leer_json_produtos(ruta_archivo):
    """
    Lee el archivo JSON de productos
    Retoma lista de productos para parametrización
    """
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        productos = json.load(archivo)

    # Extraer solo los nombres para parametrización
    nombres = [producto['nombre'] for producto in productos]

    return nombres


# Ejemplo de uso
if __name__ == "__main__":
    casos = leer_csv_login('datos/login.csv')
    print(casos)
    # Resultado: [('standard_user', 'secret_sauce', True), ...]
    # Resultado: [('standard_user', 'secret_sauce', True), ...]
