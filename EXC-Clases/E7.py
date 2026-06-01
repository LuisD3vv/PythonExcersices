class Animal:
    vertebrado = True
    def __init__(self):
        pass
    def hablar(self):
        print("Hace sonido")


class Gato(Animal):
    def __init__(self,nombre):
        self.nombre = nombre
    def hablar(self):
        print("Miau")
        super().hablar()


gato = Gato('Mike')
gato.hablar()