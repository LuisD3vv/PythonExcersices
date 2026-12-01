from pathlib import Path

BASE = Path(__file__).resolve().parent

archivo_salida = BASE / "need_restock.csv"

def productos_bajos(productos,limite):
    with open(archivo_salida,"w",encoding="utf-8") as file_wrt:
        file_wrt.write("producto,precio,stock\n") # Escribir tipo cabecera
        for p in productos:
            if p["stock"] <= limite:
                line = f"{p["nombre"]},${p["precio"]},{p["stock"]}\n" 
                file_wrt.write(line)

def calcular_valor_inventario(productos):
    total = 0
    for p in productos:
        total += p["precio"] * p["stock"]
    return total

def producto_mas_caro(productos):
    return max(productos,key=lambda x: x["precio"])

productos = [
    {"nombre": "Teclado", "stock": 8, "precio": 350},
    {"nombre": "Mouse", "stock": 3, "precio": 180},
    {"nombre": "Monitor", "stock": 0, "precio": 2200},
    {"nombre": "Cable", "stock": 15, "precio": 80},
    {"nombre": "Audifonos", "stock": 2, "precio": 450}
]

if __name__ == "__main__":
    productos_bajos(productos,3)
    print(f"Total Inventario: ${calcular_valor_inventario(productos)}")
    print(f"Producto mas caro: {producto_mas_caro(productos)}")