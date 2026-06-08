from os import system

class Humano:
    def __init__(self,nombre):
        self.nombre = nombre
        self.vida = 100
        self.ataque = 10
    
    def restar_vida(self):
        self.vida = self.vida- 10 

class Villano:
    def __init__(self,nombre):
        self.nombre = nombre
        self.vida = 100
        self.ataque = 10
    
    def restar_vida(self):
        self.vida = self.vida- 10

villano1 = Villano('Ultraman')
humanano1 = Humano('Platicman')


class Juego:
    def pelear(self):
        system("clear")
        print("Quieres atacar?")
        while True:
            print("1 Atacas villano 2 Atacas Heroe")
            if villano1.vida <=0 or humanano1.vida <=0:
                print("se acabo")
                break
            print(f"Villano: {villano1.vida} humano: {humanano1.vida}")
            try:
                op = int(input(">> "))
                if op == 1:
                    print("Ataque a villano realizado")
                    print("--------------------------")
                    villano1.restar_vida()
                if op == 2:
                    print("Ataque a heroe realizado")
                    print("--------------------------")
                    humanano1.restar_vida()
            except ValueError:
                print("opcion invalida")

iniciar = Juego()
iniciar.pelear()