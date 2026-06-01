class Personaje:
    def __init__(self,nombre,vida):
        self.nombre = nombre
        self.vida = vida

    def ataque(self):
        print("Ataque")

class Guerrero(Personaje):
    def __init__(self,nombre,vida,fuerza):
        super().__init__(nombre,vida)
        self.fuerza = fuerza

    def ataque(self):
        super().ataque()
        print(f"{self.nombre} ataca con su espada")


class Mago(Personaje):
    def __init__(self,nombre,vida,mana):
        super().__init__(nombre,vida)
        self.mana = mana
    def ataque(self):
        super().ataque()
        print(f"{self.nombre} realiza un ataque magico")

link = Guerrero("Link",100,100)
doctor_strange = Mago("Stephen Strange",100,100)

link.ataque()
doctor_strange.ataque()


#super() es el mecanismo elegante para reutilizar comportamiento del padre sin copiar código.