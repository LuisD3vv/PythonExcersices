from rich.console import Console
from rich.table import Table
from rich import print
from os import system
from servicios import Banco

"""
    simular una sistema bancario
    utilizando triggers.
""" 


console = Console()
tabla = Table(title="Bancoppel")

def menu():
    tabla.add_column("[green]Que operacion deseas realizar[/green]")
    tabla.add_row("1) Aperturar cuenta")
    tabla.add_row("2) Consultar saldo")
    tabla.add_row("3) Depositar")
    tabla.add_row("4) Retirar")
    tabla.add_row("5) Eliminar cuenta")
    tabla.add_row("6) Salir")
    console.print(tabla)

def main():
    system("clear")
    banco = Banco()
    console.clear()
    menu()
    while True:
        try:
            op = int(input("Escribe la opcion: "))
            match op:
                case 1:
                    banco.crear_cuenta()
                case 2:
                    banco.consultar_saldo()
                case 3:
                    banco.validar_movimiento('D')
                case 4:
                    banco.validar_movimiento('R')
                case 5:
                    banco.eliminar_cuenta()
                case 6:
                    break
                case _:
                    print("[blue] opcion no valida [/blue]")
        except ValueError:
            print("[red]La opcion debe ser un numero[/red]")
        except KeyboardInterrupt:
            print("[red]Regresando al menu[/red]")
main()

