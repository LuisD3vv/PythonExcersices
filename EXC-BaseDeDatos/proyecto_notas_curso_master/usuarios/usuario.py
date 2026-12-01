from datetime import datetime
import hashlib
import  usuarios.conexion  as conexion

# conexion traida del modulo conexion, con mysql.connector
connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:

    def __init__(self, nombre, apellido, email, psswd):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.psswd = psswd

    def registrar(self):
        fecha = datetime.now()
        
        #cifrar contrasena
        
        cifrado = hashlib.sha256()
        cifrado.update(self.psswd.encode('utf8'))# convertir en objeto bite
        
        ("%y-%m-%d") #anno/mes/dia
        query = "INSERT INTO usuarios VALUES(null,%s,%s,%s,%s,%s)"
        datos_usuario = (self.nombre,self.apellido,self.email,cifrado.hexdigest(),fecha)
        
        try:
            cursor.execute(query, datos_usuario) # separamos query, de datos, buena practica.

            database.commit() # sobre la conexion
            result = [cursor.rowcount, self]
        except:
            result = [0, self]
        return result
    
    def identificar(self):
        # consulta para comprobar si existe el usuario
        query = "select * from usuarios where email = %s and password = %s"
        
        cifrado = hashlib.sha256()
        cifrado.update(self.psswd.encode('utf8'))# convertir en objeto bite
        
        # datos para la consulta
        usuario = (self.email,cifrado.hexdigest())
        
        cursor.execute(query,usuario)
        
        result  = cursor.fetchone()
        return result
