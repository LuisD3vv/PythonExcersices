# Ejemplo 1
class Persona:
    nombre = "Lissandro"
    
p = Persona()
print(getattr(p,"nombre"))

# Ejemplo 2
# print(getattr(p,"edad"))
# -> object Persona has no atribute edad

# Ejemplo 3

print(getattr(p,"edad", "Atributo no encontrado"))

# Ejemplo 4 y 5
print(p.nombre)
print(__name__)

class Perro:
    def ladrar(self):
        print("Guau")

p = Perro()

metodo = getattr(p,"ladrar")

metodo()
print(type(metodo))
# metodo contiene el metodo existente de "ladrar" de Perro


class Calculadora:
    def sumar(self):
        print(2+2)
    def restar(self):
        print(5-2)
        
c = Calculadora()

accion = "sumar"

getattr(c,accion)() # ejcutar directamente el metodo

# getattr() permite acceder a atributos o métodos usando un nombre que puede venir de una variable.

# cuando el nombre del atributo o método no se conoce hasta tiempo de ejecución.