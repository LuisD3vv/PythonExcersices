import pandas as pd
from pathlib import Path
import json

# sintaxis intersante [[]] que crea?

BASE  = Path(__file__).resolve().parent

archivo_json = BASE / "empleados.json"

with open(archivo_json,"r",encoding="utf-8") as file:
    datos = json.load(file)

# abrir y generar dataframe, json detecta diccionarios anidados y los aplana en columnas
df = pd.json_normalize(
    datos,
    record_path=["empleados"], # desempaqueta empelados (filas)
    meta=["empresa"] #desempaqueta empresa (a considear)
)

print(df)

# columnas separdas

nombre_departamento = df["departamento.nombre"]
piso_departamento = df["departamento.piso"]
print(nombre_departamento)
print(piso_departamento)

# mostrar el data

print(df)
filtro = df[df["departamento.nombre"].str.contains("Ventas")]
print(filtro)

# # df_explode = df.explode("habilidades") # crea una fila por cada habilidad
# print(df_explode) # expande las listas creando nuevas filas
df["habilidades"] = df["habilidades"].str.join(" ")
print(df)


# sintaxis de doble comilla
"""
df["nombre"] devuelve una serie
df[["nombre"]] devuelve un dataframe
df[["nombre","salario"]] devuelve un dataframe con dos columas
"""