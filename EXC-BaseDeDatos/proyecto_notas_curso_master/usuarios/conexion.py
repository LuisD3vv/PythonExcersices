import mysql.connector


def conectar():
    database = mysql.connector.connect(
            host="localhost",       # o la IP de tu servidor
            user="mysqluser",      # por ejemplo: root
            password="123456", # tu contraseña de MySQL
            database="master_python", # similar a usar use bd en sql
            port=3306
    )
    cursor = database.cursor(buffered=True) # permitir varias consultas simultaneas
    return [database, cursor]
