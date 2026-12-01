class Jugador:
    def __init__(self,nombre,posicion):
        self.nombre = nombre
        self.posicion = posicion

# cada equipo temdra su lista de jugadores
class Equipo:
    def __init__(self,nombre):
        self.nombre = nombre
        self.jugadores = []

    #self es cada equipo u instancia
    def agregar_jugador(self,jugador):
        self.jugadores.append(jugador)

    def mostrar_equipo(self):
        print(f"Equipo {self.nombre}")
        for i in self.jugadores:
            print(i.nombre,i.posicion)

jugador1 = Jugador("Lissandro","delantero")
jugador2 = Jugador("eduardo","portero")
jugador3 = Jugador("william","defensa")

eq = Equipo("mexico")

eq.agregar_jugador(jugador1)
eq.agregar_jugador(jugador2)
eq.agregar_jugador(jugador3)

eq.mostrar_equipo()


eq2 = Equipo("sudafrica")

jugador1 = Jugador("Lissandruk","delantero")
jugador2 = Jugador("eduakutun","portero")
jugador3 = Jugador("williamsen","defensa")

eq2.agregar_jugador(jugador1)
eq2.agregar_jugador(jugador2)
eq2.agregar_jugador(jugador3)

eq2.mostrar_equipo()