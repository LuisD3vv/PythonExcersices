from datetime import datetime,timedelta

class Producto:
    def __init__(self,nombre,precio,stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    
    # Metodos dunder / que hace tu clse con funciones normales nativas de python

class Carrito:
    def __init__(self):
        self.carrito = [] # guardar los productos en un carrito

    def agregar_productos(self,producto):
        self.carrito.append(producto)

    def mostrar_carrito(self):
        for producto in self.carrito:
            print(producto.nombre)
            print(producto.precio)
            print(producto.stock)

class ItemCarrito:
    pass

# calcular el total
class Pedido:
    def __init__(self,carrito):
        self.carrito = carrito # lista obtenida desde carrito alv
        self.total = 0

    def calcular_total(self):
        total = 0
        for producto in self.carrito:
            # esto esta mal, debe ser por productos que el cliente seleccione junto con su cantida
            total+= (producto.precio * producto.stock)
        print(f"${total}")

prod1 = Producto("Vive Cien",21,10)
prod2 = Producto("Pepsi Black",7,20)

car = Carrito()

while True:
    print("1) Agregar producto 2) ver total actual")
    try:
        eleccion = int(input("opcion: "))
        if eleccion == 1:
            nombre = input("Producto: ")
            precio = float(input("precio unitario: "))
            stock = int(input("cantidad: "))

            nuevo_producto = Producto(nombre,precio,stock)
            car.agregar_productos(nuevo_producto)
        if eleccion == 2:
            ped = Pedido(car.carrito)
            ped.calcular_total()
    except ValueError:
        print("opcion no numerica")

