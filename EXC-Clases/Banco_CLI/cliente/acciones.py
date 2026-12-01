from cliente import cliente as modelo
from utilidades import generar_numero_cuenta as gen
from cliente import conexion
from banco import acciones

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Acciones:
    def alta_cuenta(self,usuario):
        query = "select id from clientes where nombre like %s"
        
        try:
            cursor.execute(query, (usuario.nombre,))
            result = cursor.fetchone()
            if len(result) >= 1: # porque retora una lista
                query = "insert into cuentas (numero_cuenta,cliente_id,capital) values(%s,%s,%s)"
                
                datos = (gen(),result[0],0) # estaba enviando la funcion completa gen en lugar de su resultado ()
                cursor.execute(query,datos)
                
                database.commit()
                if cursor.rowcount >= 1:
                    print(f"Exito, se dio de alta la cuenta del usuario {usuario.nombre}.")
        except Exception as e:
            print(f"Ocurrio una excepcion {e}")
    
    def registro(self):
        print("Bienvenido al menu de registro")

        try:
            # falta verificar campo por campo usando regaex
            nombre = input("Cual es tu nombre?: ")
            apellido = input("Cual es tu apellido?: ")
            email = input("Cual es tu email?: ")
            psswd = input("Cual es tu contrasena?: ")
            
            usuario = modelo.Cliente(nombre,apellido,email,psswd)
            registro = usuario.crear()
            
            if registro[0] >= 1:
                print("Registro exitoso")
                self.alta_cuenta(usuario)
            else:
                print("Hubo un error al registrate")
                
        except Exception as e:
            print(f"Error al registrate: {e}")
            
    def login(self):
        print("Primero, debes de identificarte")
        try:
            email= input("Ingresa tu email: ")
            psswd = input("Ingresa tu contrasena: ")
            
            cliente_log = modelo.Cliente('','',email,psswd)
            login = cliente_log.autentificar()
            
            if email == login[3]:
                banco = acciones.Acciones()
                print("""
                Que operacion deseas realizar
                    1) Transferir ->
                    2) Depositar <-
                    3) Retirar ->
                    4) Volver
                """)
                
                while True:
                    try:
                        op = int(input(">> "))
                        match op:
                            case 1:
                                banco.realizar_transferencia(login)
                            case 2:
                                banco.realizar_deposito(login)
                            case 3:
                                banco.realizar_retiro(login)
                            case 4:
                                exit()
                            case _:
                                print("opcion no valida")
                                continue
                    except ValueError as ve:
                        print("La opcion debe ser numerica")
                
        except Exception as e:
            print(e)
            print("La contrasena y/o el correo son incorrectos, intenta de nuevo.")