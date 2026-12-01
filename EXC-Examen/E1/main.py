import pandas as pd
from pathlib import Path

# str.contains([])

BASE = Path(__file__).resolve().parent

archivo = BASE / "empleados.csv"

df = pd.read_csv(archivo)

primeras_3_filas = df.head(3)

print(primeras_3_filas)

# filter tambien puede trabajar con items, like y regex
filtro_dos_columnas =df.filter(["nombre","salario"])

print(filtro_dos_columnas)

promedio = df["salario"].mean()

print(f"Salario Promedio: {promedio}")

superiores_a = df[df["salario"]>15000]
print("Salarios superiores a  15000:")
print(superiores_a)