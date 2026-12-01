import mysql.connector 


# esta base de datos esta en la version mysql de windows, en la maquina virtual wsl hay otra
conexion = mysql.connector.connect(
    host="127.0.0.1",port=3306,
    user="LuisPruebas",password="sabina",
    database="iris_db"
)

print("Conectado",conexion.is_connected())

cursor = conexion.cursor()
sql = """INSERT INTO iris (sepal_length, sepal_width,
petal_length, petal_width, species)
VALUES (%s, %s, %s, %s, %s)"""
cursor.execute(sql, (5.1, 3.5, 1.4, 0.2, "setosa"))
conexion.commit()
cursor.execute("SELECT * FROM iris")
for fila in cursor.fetchall(): print(fila)


conexion.close()