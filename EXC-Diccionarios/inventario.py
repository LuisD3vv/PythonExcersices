import os
import datetime
import rich
# referencias en memoria?, que reata es

def regresar_menu():
    # funcion un poco inutil, pero evita repetir codigo
    print("Presiona ( X ) para regresar al menu ( enter ) para continuar")
    salir = input("<< ")
    if salir == "X":
        return True
    return False

def menu_validaciones(tipo):
    # iterable de las opciones que se reemplazaran segun el tipo
    validaciones = []
    condiciones = []
    
    match tipo:
        case "n":
            while True:
                print("ingresa el nombre del producto")
                nombre = input(">> ")
                if not nombre.strip():
                    print("Ingresa el nombre del producto.")
                else:
                    return nombre
        case "p":
            while True:
                print("ingresa el precio del producto")
                try:
                    precio = float(input(">> "))
                    if precio <=0.0 or precio <= 0:
                        print("el precio debe ser mayor a cero.")
                    else:
                        return precio
                except ValueError:
                    # Que?
                    print("ingresa un numero")
        case "s":
            while True:
                print("Cantidad del producto")
                try:
                    stock = int(input(">> "))
                    if stock <= 0:
                        print("la cantidad no puede ser menor a 0.")
                    else:
                        return stock
                except ValueError:
                    print("la cantidad del producto debe ser un numero.")
            
    validaciones = (
        # encapsular validaciones
        # mensaje,tipo,condicion
    )

def buscar_producto(inventario,nombre)-> bool:
    for producto in inventario:
        if nombre == producto["nombre"]:
            return producto # devuelve el diccionario completo del objeto
    return False


def agregar_producto(inventario):
    # manejar salidas del usuario, no podemos obligarlo a que siga escribiendo
    print("-= Agregar nuevo producto =-")
    if regresar_menu():
        return
    nombre = menu_validaciones("n")
    precio = menu_validaciones("p")
    stock = menu_validaciones("s")
    
    # crear nuevo diccionario
    nuevo = {
        "nombre":nombre,
        "precio":precio,
        "stock":stock
    }
    
    inventario.append(nuevo)
    if nuevo in inventario:
        print("Producto agregado correctamente.")
    else:
        print("El producto no se agrego correctamente.")

def mostrar_inventario(inventario):
    print("-= Productos disponibles =-")
    if not inventario:
        print("inventario vacio.")
        return 
    for producto in inventario:
        print("-"*25)
        print(f"Producto: {producto["nombre"]}\nPrecio ${producto["precio"]}\nStock {producto["stock"]}")


def actualizar_stock(inventario) -> bool:
    print("-= Actualizacion de stock =-")
    if regresar_menu():
        return
    nombre =menu_validaciones("n")
    existencia = buscar_producto(inventario,nombre)
    cantidad =menu_validaciones("s")  
    if not existencia:
        return False
    # ya tenemos directamente el prodcuto entero
    existencia["stock"]+=cantidad
    return True

def eliminar_producto(inventario)-> bool:
    print("-= Eliminacion de producto =-")
    if regresar_menu():
        return
    nombre = input("Nombre del producto: ")    
    existencia = buscar_producto(inventario,nombre)
    if not existencia:
        return False
    # borrar cuando tenemos el diccionario exacto
    inventario.remove(existencia)
    return True

def menu(inventario) -> None:
    # fecha = datetime.datetime.now()
    while True:
        print("*"*60)
        print(f"""
            Bienvenido a tiendas Alex
            
            1) Agregar producto
            2) Mostrar producto
            3) Actualizar Stock
            4) Eliminar producto
            5) Salir
            """)
        print("¿Que deseas realizar?")
        try:
            seleccion = int(input(">> "))
            match seleccion:
                case 1:
                    agregar_producto(inventario)
                case 2:
                    mostrar_inventario(inventario)
                case 3:
                    actualizar_stock(inventario)
                case 4:
                    resultado = eliminar_producto(inventario)
                    if resultado:
                        print("Producto eliminado.")
                case 5:
                    exit()
                case _:
                    print("Elige una opcion valida.")
        except ValueError:
            print("Opcion no numerica.")

def main(inventario):
    menu(inventario)

if __name__ == '__main__':
    # limpiar pantalla segun el sistema
    os.system("cls" if os.name == 'nt' else "clear")
    inventario = [
        {
            "nombre":"Vive Cien",
            "precio":17.99,
            "stock":5
        }
    ]
    main(inventario)