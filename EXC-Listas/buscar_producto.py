
def buscar_producto(inventario,nombre) -> list|None:
    # solo necesitamos encontrar el producto
    for producto in inventario:
        if nombre == producto[0]:
            return producto
    return None

def main():
    productos = [
        ["Laptop", 18000, 5],
        ["Mouse", 350, 20],
        ["Teclado", 800, 8],
        ["Monitor", 4200, 3]
    ]
    while True:
        nombre = input("Ingresa el nombre del producto: ")
        if not nombre.strip():
            print("Campo vacio.")
        else:
            break
    return buscar_producto(productos, nombre.capitalize())

if __name__ == '__main__':
    resultado = main()
    if resultado is None:
        print("Producto no encontrado.")
    else:
        print("Producto encontrado")
        print(resultado)