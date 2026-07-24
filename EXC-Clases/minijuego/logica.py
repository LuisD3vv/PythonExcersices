
from subprocess import call # es como usar os.system pero es mas seguro y recomendado
from random import randint
#Sobrecarga de metodos?

class Personaje:
    ...

class Humano:
    def __init__(self,nombre):
        self.nombre = nombre
        self.vida = 100
        self.ataque_basico = 10

    def restar_vida(self):
        self.vida = self.vida - 10 
    
    def curar(self):
        self.vida = self.vida + 10

class Villano:
    def __init__(self,nombre):
        self.nombre = nombre
        self.vida = 100
        self.ataque_basico = 10
    
    def restar_vida(self):
        self.vida = self.vida - 10
    
    def curar(self):
        self.vida = self.vida + 10 


villano1 = Villano('Ultraman')
humano1 = Humano('Platicman')

class Juego:
    
    def impresion_vida(self):
        print(f"vida: {villano1.vida}: {humano1.vida}")

    def impresion_formato(self):
        print("-"*25)
    def verificar_ganador(self):
        if villano1.vida ==0:
            print("gano el puto jugador")
            return 0
        if humano1.vida ==0:
            print("gano el puto villano")
            return 1
    def control_cpu(self):
        op = randint(0,1)
        if op == 0:
            print("El villano ataco")
            humano1.restar_vida()
        if op == 1:
            if villano1.vida == 100:
                pass
            else:
                print("El villano se curo")
                villano1.curar()
    def generar_turno(self):
        return randint(0,1)
    
    def iniciar_juego(self):
        call("clear")
        print("----- Iniciando -----")
        turno  = self.generar_turno()    
        while True:
            if self.verificar_ganador() in (0,1):
                # Reiniciar contadores de vida.
                villano1.vida = 100
                humano1.vida =100
                break
            if turno == 1:
                self.impresion_formato()
                print("[ es el turno del jugador ]")
                try:
                    self.impresion_formato()
                    print("Que deseas realizar\n1) Atacar\n2) Curarte" )
                    op = int(input(">> "))
                    if op == 1:
                        print("has atacado")
                        villano1.restar_vida()
                    if op == 2:
                        if villano1.vida == 100:
                            print("tienes la salud completa mamon")
                        else:
                            print("has recuperado vida")
                            humano1.curar()
                except ValueError:
                    print("opcion invalida")
            
                self.impresion_vida()
                turno = 2
            if turno == 2:
                self.impresion_formato()
                print("[ es el turno del cpu ]")
                self.control_cpu()
                self.impresion_vida()
                turno = 1

iniciar = Juego()
iniciar.iniciar_juego()