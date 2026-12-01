import rich
from cliente import acciones

# crear objeto de acciones para el cliente
accion = acciones.Acciones()

def main():
    print("""
        Bienvenido a Mercado Pago
            Que deseas realizar
            1) Identificarte
            2) Abrir cuenta
            3) Salir
        """)
    
    while True:
        try: 
            op = int(input(">> "))
            break
        except ValueError:
            print("La opcion debe ser un numero")
    match op:
        case 1:
            accion.login()
        case 2:
            accion.registro()
        case 3:
            exit
        case _:
            print("opcion no disponible")
            
if __name__ == '__main__':
    main()