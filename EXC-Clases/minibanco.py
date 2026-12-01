clientes = [

]

class Cuenta:
    def __init__(self, numero,nombre,cantidad):
        self.numero = numero
        self.nombre = nombre
        self.cantidad = cantidad
    
    def __str__(self):
        print(self.numero,self.nombre,self.cantidad)

    def depositar(self):  
        print("Ingresa la cantidad que deseas depositar")
        try:
            cantidad = float(input(">> "))
        except ValueError:
            print("La cantidad debe ser numerica")

        if cantidad <=0 :
            print("La cantidad debe ser mayor a cero")
        else:
            self.cantidad += cantidad
            
    def retirar(self):
        print("Ingresa la cantidad que deseas retirar")
        try:
            cantidad = float(input(">> "))
        except ValueError:
            print("La cantidad debe ser numerica")

        if cantidad > self.cantidad :
            print("no cuentas con esa cantidad en tu cuenta.")
        else:
            self.cantidad -= cantidad

    def transferir(self):
        print("Ingresa la cuenta destino")
        try:
            numero_cuenta = int(input(">> "))
        except ValueError:
            print("La numero_cuenta debe ser numerica")
    
        exist = False
        indx = None
        
        if numero_cuenta != self.numero:
            for x in clientes:
                if x.numero == numero_cuenta:
                    indx = clientes.index(x)
                    exist = True
        else:
            print("No te puedees transferir a ti mismo")
            return
        
        if exist:
            print("Ingresa la cantidad que deseas transferir")
            try:
                cantidad_transferencia = float(input(">> "))
            except ValueError:
                print("La cantidad debe ser numerica")

            if cantidad_transferencia <=0:
                print("La cantidad debe ser mayor a cero")
            elif cantidad_transferencia > self.cantidad:
                print("No puedes trasnferir con tu saldo actual ")
                
            else:
                clientes[indx].cantidad += cantidad_transferencia
                print("---------------------")
                print("Transferencia exitosa")
                print(f"Saldo anterior = ${self.cantidad + cantidad_transferencia}")
                print(f"Saldo actual = ${self.cantidad}")
                print(f"Cuenta: {numero_cuenta}")
                print("---------------------")


    def menu(self):
        while True:
            print(f"Balance: ${self.cantidad}")
            print("""
                Que deseas realizar
                1 ) Depositar / depo
                2 ) Retirar / reti
                3 ) Transferir / tras
                4 ) Salir / sa
                """)
            opcion = input(">> ")
            match opcion:
                case "depo":
                    self.depositar()
                case "reti":
                    self.retirar()
                case "tras":
                    self.transferir()
                case "sa":
                    exit()

luis = Cuenta(19528957,"Luis",2500)
eduardo = Cuenta(12,"Eduardo",2000)
clientes.append(luis)
clientes.append(eduardo)
luis.menu()


for cli in clientes:
    print(cli)