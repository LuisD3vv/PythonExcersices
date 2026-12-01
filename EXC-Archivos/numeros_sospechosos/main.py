from pathlib import Path

BASE = Path(__file__).resolve().parent

datos = BASE / "numeros.txt"

salida = BASE / "reporte.txt"

# estadisticas
enteros = []
numeros_duplicados = []
cant_ceros = 0

todos = []
# leer archivo
with open(datos, "r", encoding="utf-8") as file, open(salida, "w", encoding="utf-8") as f_write:
    # guardamos numeros positivos y ceros
    for i in file.readlines():
        i_num = int(i)
        if i_num in todos:
            numeros_duplicados.append(i_num)
        else:
            todos.append(i_num)
        if i_num > 0:
            enteros.append(i_num)
        if i_num == 0:
            cant_ceros += 1
    
    # tenemos que iterar la lista de los enteros

    f_write.write(f"Numeros Positivos: {enteros}\n")
    f_write.write(f"Numeros Duplicados: {numeros_duplicados}\n")
    f_write.write(f"Cantidad de Ceros: {cant_ceros}\n")
