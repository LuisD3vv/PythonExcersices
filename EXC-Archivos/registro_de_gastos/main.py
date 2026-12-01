from pathlib import Path
import mysql.connector
import csv
import os

BASE = Path(__file__).resolve().parent

file_export = BASE / "gastos.csv"
# aqui mismo haremos la conexion de mierda

con = mysql.connector.connect(
    host="127.0.0.1",
    user="LuisPruebas",
    password="sabina",
    database="pruebas",
    buffered=True
)

cursor = con.cursor()
print(con.is_connected())


def exportar(diccio):
    with open(file_export,mode="w",newline='') as file:
        campos = [
            "cantidad",
            "concepto"
        ]
        escritor = csv.DictWriter(file,fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(diccio)
    if Path.exists(file_export):
        print("Tu archivo se creo correctamente.")

def bajar_datos():
    filas = []
    try:
        query = "select cantidad, concepto from gastos"
        cursor.execute(query)
        for fila in cursor.fetchall():
            cant,concet = fila
            filas.append({"cantidad":cant,"concepto":concet})
    except mysql.connector.Error as e:
        print(e)
    if filas:
        exportar(filas)
    else:
        print("No se bajaron correctamente los datos")


def guardar_cantidad(cantidad,concepto):
    try:
        query = "INSERT INTO gastos(cantidad,concepto) VALUES (%s,%s)"
        cursor.execute(query,(cantidad,concepto))
        if cursor.rowcount > 0:
            print("Datos ingresados correctamente")
        con.commit()
    except mysql.connector.Error as e:
        print(e)

def agregar_gasto():
    print("-- Bienvenido --")
    print("Ingresa la cantidad del gasto: ")
    cant_gasto = float(input(">> "))
    print("Ingresa el concepto FIN para salir")
    lineas = []
    while True:
        l = input(">> ")
        if l == "FIN":
            break
        lineas.append(l)
    concepto_limpio = " ".join(lineas)

    print("Aqui estan los datos")
    print(cant_gasto)
    print(concepto_limpio)

    guardar_cantidad(cant_gasto,concepto_limpio)

def main():
    print("Que quieres hacer")
    print("1) Agregar gasto\n2) Exportar Gastos\n3) Salir")
    op = int(input(">> "))
    match op:
        case 1:
            agregar_gasto()
        case 2:
            bajar_datos()
        case 3:
            exit
        case _:
            print("opcion invalida")

if __name__ =="__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()