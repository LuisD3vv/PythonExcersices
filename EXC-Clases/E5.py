class Vehiculo:
    def __init__(self,marca):
        self.marca = marca

    def encender(self):
        print(f"El auto se ha encendido {self.marca}")


class Carro(vehiculo):
    def __init__(self,marca,modelo):
        super().__init__(marca)# funcion que devuelve una referencia al padre
        self.modelo = modelo
    # no necesesario traer los metodos al menos de que se quiera sobreescribir

auto1 = vehiculo('chevrolet')
modelo1 = Carro('chevrolet','camaro')

modelo1.encender()