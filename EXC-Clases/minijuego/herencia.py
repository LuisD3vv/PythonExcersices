class Vehiculo:
    def __init__(self,marca,modelo):
        self.marca = marca
        self.modelo = modelo
    
    def encender(self):
        print("vehiculo encendido")
    def mostrar_info(self):
        print(f"{self.marca} {self.modelo}")
        
class Auto(Vehiculo):
    # super llama al init de Vehiculo
    def __init__(self,marca,modelo):
        super().__init__(marca,modelo)
    def encender(self):
    # sobrescribee al meetodo original, no es sobrecarga, python no tiene
        print("el auto ha arrancado")
    # llamamos al original
        super().encender()

class Moto(Vehiculo):
    def __init__(self,marca,modelo):
        super().__init__(marca,modelo)
    def encender(self):
    # sobrescribee al metodo original
        print("La moto ha arrancado")

class Camion(Vehiculo):
    def __init__(self,marca,modelo):
        super().__init__(marca,modelo)

    def encender(self):
    # sobrescribee al meetodo original
        print("el camion ha arrancado")
        
lomita = Camion("lomita","mercedez benz")
lomita.mostrar_info() # metodo heredado del padre
coche = Auto("camaro","bumblebee")
coche.mostrar_info()
moto = Moto("Italika","rx90z")
moto.mostrar_info()
lomita.encender()
coche.encender()
moto.encender()
# Moto.encender() falta objeto

# locals - globals imprimri variables localees y globales