import hashlib
from cliente import conexion
from datetime import datetime

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Cliente:
    def __init__(self,nombre,apellido,correo,passwrd):
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.passwrd = passwrd

    def crear(self):
        fecha = datetime.now().strftime("%y-%m-%d")
        
        # cifrar contras
        
        cifrado = hashlib.sha256()
        cifrado.update(self.passwrd.encode('utf8'))
        
        query = """insert into clientes values (null,%s,%s,%s,%s)"""
        
        cliente = (self.nombre,self.apellido,self.correo,cifrado.hexdigest())
        
        try:
            cursor.execute(query,cliente)
            database.commit()
            result = [cursor.rowcount,self] # self es todo el objeto
        except:
            result = [0,self]
        return  result
    
    def autentificar(self):
        query = """select * from clientes where correo = %s and passwrd = %s"""
        
        cifrado = hashlib.sha256()
        cifrado.update(self.passwrd.encode('utf8'))
        
        cliente = (self.correo,cifrado.hexdigest())
        
        cursor.execute(query,cliente)
        
        result = cursor.fetchone()
        return result