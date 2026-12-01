from pathlib import Path
import json
import pandas as pd


BASE = Path(__file__).resolve().parent

archivo_json = BASE / "clientes_pedidos.json"

with open(archivo_json, "r", encoding="utf-8") as file:
    datos = json.load(file)


# aplanado como tabla, ideal parfa limpiar datos
df = pd.json_normalize(
    datos,
    record_path=["pedidos"],
    # las sublistas sirven para indicar rutas hacia claves anidadas
    # en este ejemplo es cliete{nombre,ciudad}
    meta=["id", ["cliente", "nombre"], ["cliente", "ciudad"]]
)

# • Limpiar y normalizar los textos y montos, necesitamos usar el .str.metodo, podemos concatenarlos
df["total"] = (df["total"]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.strip()
                )
df["total"] = pd.to_numeric(df["total"], errors="coerce").fillna(0)

df["cliente.nombre"] = (df["cliente.nombre"]
                        .str.strip()
                        .str.title()
                        )
df["cliente.ciudad"] = (df["cliente.ciudad"]
                        .str.strip()
                        .str.title()
                        )
# • Eliminar duplicados y valores nulos, pandas es como declarativo, tienes que explicar y reasigar manual
df =df.drop_duplicates(subset=["folio"])
# df.dropna()
print(df)
# • Sumar totales por cliente o ciudad
solo_total = df.filter(["total", "id"])
print(solo_total)
# as index es para no convertir a id en un indice y que siga siendo una tabla
total = df.groupby(["id", "cliente.nombre"], as_index=False)["total"].sum()
print(total)
