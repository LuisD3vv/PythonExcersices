class CuentaBancaria:
    def __init__(self,titular,saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self,cantidad):
        self.saldo = self.saldo + cantidad

    def retirar(self,cantidad):
        if cantidad > self.saldo:
            print("No tienes suficiente saldo")
            return
        self.saldo = self.saldo - cantidad
    
    def mostrar_saldo(self):
        print(f"Disponible ${self.saldo}")


cuenta1 = CuentaBancaria("Lissandro",19000)
cuenta1.depositar(100)
cuenta1.retirar(102000)
cuenta1.mostrar_saldo()