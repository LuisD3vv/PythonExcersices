# Hecho Por Luis Alejandro Aguilar Soberanes | Ciencia de Datos GPO 3-1
import pandas as pd
import requests as req

url = "https://jsonplaceholder.typicode.com/posts"
response = req.get(url)

data_json = response.json()
response.raise_for_status()

df_resp = pd.DataFrame(data_json)

cant_post = df_resp["userId"].count()
print(cant_post)

cant_post_por_id = df_resp["userId"].value_counts()
print(cant_post_por_id)

df_qui = df_resp["title"].str.contains("qui",case=False,na=False)
print(df_resp[df_qui])