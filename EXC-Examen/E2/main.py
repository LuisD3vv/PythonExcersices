import pandas as pd

datos = {
    "producto": ["Laptop", "Mouse", "Teclado", "Monitor", "Laptop"],
    "precio": ["15000", "250", None, "4500", "15000"],
    "cantidad": [2, 10, 5, None, 3],
    "fecha": [
        "2026-01-10",
        "2026-01-11",
        "2026-01-12",
        "2026-01-13",
        "2026-01-14"
    ]
}

df = pd.DataFrame(datos)

print(df)

# coerce es para valores no convertibles, los hara NaN
df["precio"] = pd.to_numeric(df["precio"],errors="coerce")
df["fecha"] = pd.to_datetime(df["fecha"],errors="coerce")

# verificar 
print(df.describe()) # estadisticas
print(df.info()) # estructra, tipos y valores no nulos

valores_nulos = df.isnull() # df.empty
print(valores_nulos)

# rellenar
#df["precio"] = df["precio"].fillna(0) # llena los nan de precio0

df["precio"] = df["precio"].fillna(df["precio"].mean()) # con prmedio
df["cantidad"]=df["cantidad"].fillna(0)
print(df)

# nueva columna, si no cambiamos el tipo de dato multiplica la cadena
df["total"] = df["precio"] * df["cantidad"]

print(df)