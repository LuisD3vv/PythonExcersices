import mysql.connector 


conexion = mysql.connector.connect(
    host="127.0.0.1",port=3306,
    user="LuisPruebas",password="sabina",
    database="iris_db"
)

print("Conectado",conexion.is_connected())
conexion.close()