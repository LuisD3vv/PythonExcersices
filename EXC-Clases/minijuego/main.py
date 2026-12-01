#from rich, import print
from logica import Juego

# sirve pero le falta orden a la impresion

def main():
    actual_game = Juego()
    while True:
        try:
            print("1) Jugar \n2) Creditos\n3) salir ")
            opcion = int(input(">> "))
            match opcion:
                case 1:
                    actual_game.iniciar_juego()
                case 2:
                    print("Hecho por Lissandro")
                case 3:
                    ...
                    break
                case _:
                    print("opcion invalida")
        except ValueError:
            print("Opcion invalida")
            
            
main()