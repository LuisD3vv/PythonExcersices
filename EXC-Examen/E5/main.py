import pandas as pd

url = "https://jsonplaceholder.typicode.com/posts"

df = pd.read_json(url) # puede leer directamente la url

primeras_5 = df.head(5)
print(primeras_5)

columnas = df.filter(["userId","title","body"])
print(columnas)

conteo = df.groupby(["userId"])["title"].count()
print(conteo)

def largo(row):
    return len(row)

# aplicar a un campo especifico
df["longitud"] =df["title"].apply(largo)
# df["longitud"] =df["title"].apply(len)

# axis 0 por filas y 1 por columnas horizontal ->

print(df) 