from pathlib import Path


BASE = Path(__file__).resolve().parent

archivo_ventas = BASE / "ventas.txt"

def validar_articulo():
    while True:
        articulo = input("Ingresa el articulo: ")
        if not isinstance(articulo,str) or not articulo.strip():
            print("el nombre del articulo no debe estar vacio")
        else:
            return articulo

def validar_cantidad_precio(op):
    match op:
        case 1:
            while True:
                
                try:
                    cantidad = int(input("ingresa la cantidad: "))
                    if cantidad < 0:
                        print("La cantidad debe ser mayor a 0")
                        continue
                    return cantidad
                except ValueError:
                    print("La cantidad debe ser numerica")
        case 2:
            while True:
                
                try:
                    precio_unitario = float(input("Ingresa el precio: "))
                    if precio_unitario < 0:
                        print("El precio debe ser mayor a 0")
                        continue
                    return precio_unitario
                except ValueError:
                    print("El precio debe ser numerico")
        case _:
            print("opcion no valida")

def agregar_articulo():
    try:
        with open(archivo_ventas,"a") as file:
            articulo = validar_articulo()
            cantidad = validar_cantidad_precio(1)
            precio = validar_cantidad_precio(2)

            producto = f"{articulo},{cantidad},{precio}"
            file.write(producto+"\n")
    except FileNotFoundError:
        print("El archivo no existe.")

def leer_productos():
    print("-"*20)
    try:
        with open(archivo_ventas,"r") as file:
            next(file)
            for articulos_linea in file:
                articulo,cantidad,precio = articulos_linea.replace("\n","").split(",")
                print(f"Articulo: {articulo.capitalize()} cantidad: {cantidad} precio: ${precio} ganancia: ${round(int(cantidad)* float(precio),2)} ")
    except FileNotFoundError:
        print("El archivo no existe.")

def metricas():
    total_vendido=0
    productos = []
    try:
        with open(archivo_ventas,"r") as file: # asi evitamos cargar todo el archivo en memororia
            next(file) # saltar cabecera archivos txt o csv
            for articulo_linea in file:
                articulo,cantidad,precio = articulo_linea.replace("\n","").split(",")
                productos.append({"producto":articulo,"ventas":int(cantidad),"precio":float(precio)})
                total_vendido += float(int(cantidad) * float(precio))
    except FileNotFoundError:
        print("El archivo no existe.")
    
    if productos:
        mas_vendido = max(productos,key=lambda x: x["ventas"]) # le decimos a max como comparar un valor de un diccionario con otro.
        print(f"Producto con mas ventas: {mas_vendido['producto']} cnt: {mas_vendido['ventas']} * ${mas_vendido['precio']} = ${round(mas_vendido['ventas'] * mas_vendido['precio'],2)}")
    else:
        print("sin registros")


def main():
    print("Bienvenido a tienditas Lissandro")

    while True:
        print("Opcion a realizar")
        print("1) Agregar Productos\n2) Metricas\n3) En existencia\n4) Salir")
        try:
            op = int(input(">> "))
            match op:
                case 1:
                    agregar_articulo()
                case 2:
                    metricas()
                case 3:
                    leer_productos()
                case 4:
                    print("Saliendo")
                    break
                case _:
                    print("opcion no valida")
        except ValueError:
            print("ingresa una opcion valida")
            continue
main()