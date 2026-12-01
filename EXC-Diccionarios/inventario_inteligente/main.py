import csv
from pathlib import Path

# __file__ Es una variable especial que contiene la ruta de tu archivo actual.

BASE = Path(__file__).resolve().parent # parent es una propiedad, y es la carpeta contenedora
datos = 'productos.csv'

# mucho mas facil de trabajar con archivos y ejecutarlos desde cualquier ruta
carpeta_datos = BASE / datos

# funciona sin importar desde que ruta ejecutes el script

def cargar_productos(inventario)->dict:
    # predefiniendo structura del putisimo diccionario

    # por mientras
    valor_total = 0
    mayor_stock = ""
    bajos = []
    mas_caro = ""
    promedio_precios = 0
    suma_precio = 0
    
    # debe ir fuera para tener un mayor fijo
    mas_caro_actual = 0
    mayor_stock_actual = 0
    
    # con un solo for alv
    for producto in inventario:
        nombre,precio,cantidad = producto
        
        # El CSV reader devuelve cadenas, por eso convertimos los tipos.
        precio = float(precio)
        cantidad = int(cantidad)
        
        # valor total del inventario
        valor_total+=precio * cantidad
        
        # producto mas caro
        if precio > mas_caro_actual:
            mas_caro_actual = precio
            mas_caro = nombre
        
        # productos con bajo stock
        if cantidad < 5:
            bajos.append((nombre,cantidad))
            
        # producto con mas stock
        if cantidad > mayor_stock_actual:
            mayor_stock_actual = cantidad
            mayor_stock = nombre

        # sumar precios
        suma_precio+=precio
        
    # promedio de precios
    promedio_precios = suma_precio / len(inventario)

    # si todo sale bien se regresa
    return  {
            "valor_total":valor_total,
            "producto_mas_caro":mas_caro,
            "producto_mayor_stock":mayor_stock,
            "productos_bajo_stock":bajos,
            "promedio_precios":promedio_precios}

def limpiar_datos() -> list:
    """retorna una lista, solo procesar datos"""
    productos = []
    try:
        # una cosa es abrir y otra leer
        if carpeta_datos.is_file():
            with open(carpeta_datos,mode='r',encoding='utf8') as  file:
        
                reader = csv.reader(file)
                # saltarse la primera fila, que en este caso es la cabecera
                next(reader)
                
                for row in reader:
                    productos.append(row)
    except FileNotFoundError:
        return []
    return productos


def main():
    productos = limpiar_datos()
    if not productos:
        print("Lista vacia")
    else:
        resultado = cargar_productos(productos)
        for clave,valor in resultado.items():
            if clave == "promedio_precios":
                print(f"{clave}: {valor:.2f}")
                continue
            print(f"{clave}: {valor}")

if __name__ == '__main__':
    main()