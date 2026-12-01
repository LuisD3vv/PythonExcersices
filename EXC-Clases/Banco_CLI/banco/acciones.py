from .banco import Banco # Usar importaciones relativas (Recomendado para paquetes)
from cliente import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Acciones():
    def validar_transferencia(self,numero_cuenta,cliente):
        # validar existencia
        query = "select cliente_id from cuentas where numero_cuenta = %s and cliente_id != %s"
        
        datos = (numero_cuenta,cliente[0])

        cursor.execute(query,datos)
        result = cursor.fetchone()

        # None para un fetchone en caso de no haber coincidencia con el query
        if result is None:
            print("Error: la cuenta destino no existe, o estas intentando depositarte a ti mismo.")
        else:
            return 1
    
    def traer_numero_cuenta_cliente(self,cliente):
        query = "select numero_cuenta from cuentas where cliente_id = %s"   
        
        cursor.execute(query,(cliente[0],))
        
        numero_cliente = cursor.fetchone()

        if numero_cliente is None:
            print("No se encontro el cliente.")
        else:
            return numero_cliente[0]
        
    # acceso completo al cliente
    def realizar_transferencia(self, cliente):
        print("Ingresa el numero de cuenta al que deseas transferir")
        cuenta_destino = int(input(">> "))
        validacion = self.validar_transferencia(cuenta_destino,cliente) 
        cuenta_origen = self.traer_numero_cuenta_cliente(cliente)
        
        if validacion == 1:
            print("Ingresa la cantidad que deseas transferir")
            banco = Banco()
            while True:
                try:
                    cantidad_deposito = float(input(">> "))
                    break
                except ValueError:
                    print("La cantidad debe ser un numero")
            # con este validaremos si se realizo la trasnferencia correctamente
            banco.transferir(cantidad_deposito,cuenta_destino,cuenta_origen)
        else:
            print("No puedes transferirte a ti mismo.")

    def realizar_deposito(self):
        print("Realizando deposito")
    def realizar_retiro(self):
        print("Realizando retiro")