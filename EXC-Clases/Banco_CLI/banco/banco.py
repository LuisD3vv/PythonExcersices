import mysql
from cliente import conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Banco:
    """Clase banco que recibe los datos y el objeto cliente"""
    def transferir(self,cantidad,cuenta_destino,cuenta_origen):
        
        # forma 1 Llamar al procedimiento almacenado
        try:
            datos = (cuenta_origen, cuenta_destino, cantidad, "") # "" es para el valor out de proc
            
            resultado_args = cursor.callproc("proc_transferir",datos)
            
            # leer el parametro out con variables de sesion @nombre_proc_posicion
            cursor.execute("select @_proc_transferir_3") # parametro 4 en sql
            mensaje = cursor.fetchone()[0]
            
            if "exito" in mensaje:
                print("Transferencia Realizada con exito")
            else:
                print("No se realizo la transferencia")
            
            database.commit() # guardar cambios porque son update
            
        except mysql.connector.Error as e:
            print(f"Error al ejecutar: {e}")

    def retiro(self):
        pass
    
    def deposito(self):
        pass