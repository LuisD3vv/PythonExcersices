from pathlib import Path

BASE = Path(__file__).resolve().parent

datos = BASE / "ventas.txt"
archivo_salida = BASE / "reporte.csv"

def procesar():
    resultados = {}
    total_ventas = 0
    try:
        with open(datos,"r", encoding="utf-8") as file:
            for producto in file.readlines():
                nombre,precio,cantidad = producto.strip().split(",")
                n_cantidad = int(cantidad)
                f_precio = float(precio)
                total_ventas += f_precio * n_cantidad
                
                if nombre not in resultados:
                    resultados[nombre]=n_cantidad
                else:
                    resultados[nombre]+=n_cantidad
    except FileNotFoundError:
        print("El archivo solicitado no existe")
    return  (resultados,total_ventas)

resultado,ventas = procesar()
for p,c in resultado.items():
    print(f"{p}: {c} Unidades")
print(f"Ingreso total ${ventas}")