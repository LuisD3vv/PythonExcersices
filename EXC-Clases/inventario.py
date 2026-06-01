class Producto:
    def __init__(self,nombre,precio,stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

class Inventario():
    def agregar_stock(self,cantidad):
        print(f"Cantidad agregada {cantidad}")
        self.stock =  self.stock + cantidad
    def vender(self,cantidad):
        print(f"Cantidad vendida {cantidad}")
        self.stock =  self.stock - cantidad
    def mostrar_info(self):
        print(f"informacion del producto")
        print(f"{self.nombre} ${self.precio} {self.stock}")

producto_1 = Producto("Vive Cien",21,13)

# envolvemos al objeto dentro de la otra clase y lo pasamos como parametro, como un metodo como tal jaja
Inventario.mostrar_info(producto_1)
Inventario.agregar_stock(producto_1,10)
Inventario.vender(producto_1,12)
Inventario.mostrar_info(producto_1)