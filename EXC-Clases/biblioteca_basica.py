from datetime import datetime, timedelta
class Libro:
    '''que es un libro'''
    def __init__(self,isbn,titulo,autor,cantidad_paginas,genero,fecha_lanzamiento):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.cantidad_paginas = cantidad_paginas
        self.genero = genero
        self.fecha_lanzamiento = fecha_lanzamiento
        self.disponible = True # la disponibilidad es indivual sobre cada libro, mas facil de controlar el estado8
    
    def mostrar_libro(self):
        print(f"{self.titulo} por {self.autor} del {self.fecha_lanzamiento}")
class Usuario:
    '''definicion de cada puto usuario'''
    def __init__(self,numero_cuenta,nombre,apellido):
        self.numero_cuenta = numero_cuenta
        self.nombre = nombre
        self.apellido = apellido

    def mostrar_usuario(self):
        print(f"{self.nombre} {self.apellido} {self.numero_cuenta}")

class Biblioteca:
    '''aqui maneja los prestamos'''
    def __init__(self,libro,numero_cuenta,dias = 14):
        self.libro = libro
        self.numero_cuenta = numero_cuenta
        self.fecha_salida = datetime.now()
        self.fecha_entrega_esperada = self.fecha_salida + timedelta(days=dias) # time delta es la diferencia entre dos fechas
        self.fecha_entrega_real = None
        self.libro.disponible = False

    def registrar_devolucion(self):
        self.fecha_entrega_real = datetime.now()
        self.libro.disponible = True

    def informacion_prestamo(self):
        print(f"{self.libro} { self.numero_cuenta} {self.libro.disponible}")

# Libro de ejemplo

libro_1 = Libro("978-3-16-14180-1","Quijote de la mancha","Miguel de Cervantes",455,"Novela","1605")
libro_1.mostrar_libro()

usuario_1 = Usuario("2377","Luis","Aguilar")
usuario_2 = Usuario("1846","Eduardo","Soberanes")

# Realizar prestamo

print("Libro disponibles")
if libro_1.disponible:
    nuevo_prestamo = Biblioteca(libro_1,usuario_1.numero_cuenta,dias=7)
    print("Prestamo realizado")
    print(f"Fecha de entrega {nuevo_prestamo.fecha_entrega_esperada}")

nuevo_prestamo.registrar_devolucion()
print(libro_1.disponible)