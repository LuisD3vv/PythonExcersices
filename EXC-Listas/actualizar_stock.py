import os

# En Python, las listas son mutables y las variables guardan una referencia al mismo objeto.


# separacion de responsabilidades
def mostrar_inventario(inventario)->None:
    for producto in inventario:
        nombre, precio, stock = producto
        print("*"*20)
        print(f"{nombre}\nPrecio ${precio}\nStock {stock}")


def buscar_producto(inventario,nombre)-> list|None:
    for producto in inventario:
        if nombre == producto[0]:
            return producto

    return None


def actualizar_stock(inventario,nombre,cantidad) -> bool:
    producto = buscar_producto(inventario,nombre)
    cantidad = int(cantidad)
    if  producto is None:
        return False
    # va afuera del for para poder revisar los demas productos
    producto[2]+=cantidad
    return True


def main(inventario)-> bool:
    nombre,cantidad = input("Ingresa el nombre y la cantidad: ").split()
    return actualizar_stock(inventario,nombre.capitalize(),cantidad)


if __name__ == '__main__':
    # Opción en una sola línea (Elegante y moderna) con operador ternario
    os.system("cls" if os.name == "nt" else "clear")
    productos = [
        ["Laptop", 18000, 5],
        ["Mouse", 350, 20],
        ["Teclado", 800, 8],
        ["Monitor", 4200, 3]
    ]

    resultado = main(productos)
    if resultado:
        print("Inventario modificado")
        print("-"*20)
        mostrar_inventario(productos)
    else:
        print("No se modifico nada.")