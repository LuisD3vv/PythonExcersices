class Empleado:
    def __init__(self,nombre,salario):
        self.nombre = nombre
        self.salario = salario

# El programador es un empleado
class Programador(Empleado):
    def __init__(self,nombre,salario,lenguaje):
        super().__init__(nombre,salario)
        self.lenguaje = lenguaje

    def mostrar_info(self):
        print(f"Nombre: {self.nombre} Lenguaje: {self.lenguaje} Salario: ${self.salario}")


Lissandro = Programador("Lissandro",21000,"python")
Lissandro.mostrar_info()