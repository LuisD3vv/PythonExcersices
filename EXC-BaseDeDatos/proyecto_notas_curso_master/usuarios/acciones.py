import usuarios.usuario as modelo
import notas.acciones

class Acciones:
    
    def registro(self):
        print("OK!, Vamos a registrarte en el sistema.")
        
        try:
            nombre = input("Cual es tu nombre?: ")
            apellido = input("Cual es tu apellido?: ")
            email = input("Cual es tu email?: ")
            psswd = input("Cual es tu contrasena?: ")
            
            usuario = modelo.Usuario(nombre,apellido,email,psswd)
            registro = usuario.registrar()
            
            if registro[0] >= 1:
                print(f"Perfecto {registro[1].nombre} te has registrado con el email {registro[1].email}")
            else:
                print("No se ha completado el registro correctamente.")
        except Exception as e:
            print(f"Error al registrate: {e}")
    
    def login(self):
        print("Vale, identificate en el sistema.")
        try:
            email = input("Cual es tu email?: ")
            psswd = input("Cual es tu contrasena?: ")
            
            usuario = modelo.Usuario('','',email,psswd)
            login = usuario.identificar()
            
            if email == login[3]:
                print(f"Bienvenido {login[1]} te has registrado en el sistema con el correo {login[3]}")
                self.proximasAcciones(login)
        # capturamos la exepcion
        except Exception as e:
            print(e)
            print(type(e)) # Mensaje descriptivo (Instancia)
            print(type(e).__name__) # Categoría técnica (Clase)
            print(f"Login incorrecto, intentalo de nuevo")
        
    def proximasAcciones(self,usuario):
        ACCIONES = ["crear","mostrar","eliminar","salir"]
    
    
        print("""
            Acciones disponibles
            - Crear nota (crear)
            - Mostrar notas (mostrar)
            - Eliminar nota (eliminar)
            - Salir (salir)
            """)
        
        accion = input("que quieres realizar: ")
        hazEl = notas.acciones.Acciones()
        if accion in ACCIONES:
            if accion == "crear":
                hazEl.crear(usuario)
                self.proximasAcciones(usuario)
            elif accion == "mostrar":
                hazEl.mostrar(usuario)
                self.proximasAcciones(usuario)
            elif accion == "eliminar":
                hazEl.borrar(usuario)
                self.proximasAcciones(usuario)
            elif accion == "salir":
                print(f"Bien {usuario[1]}, hasta pronto!!")
                exit()
        else:
            print("Opcion no disponible")