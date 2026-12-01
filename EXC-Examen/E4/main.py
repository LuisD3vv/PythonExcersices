import pandas as pd
from pathlib import Path

# ocupe instalar lxml, para no usar el xml.etree.ElementTree
#lxml es una alternativa mas rapida y con soporte a XPath

BASE  = Path(__file__).resolve().parent

archivo_xml = BASE / "productos.xml"

df = pd.read_xml(archivo_xml)

print(df)

df["precio"] = pd.to_numeric( df["precio"] ,errors="coerce")

# filtrar
filtro = df[df["precio"]>500]
print(filtro)
agrupado = df.groupby("categoria")["precio"].mean()
agrupado_varias_estadisticas = df.groupby("categoria")["precio"].agg(
    ["mean","max","min","count"]
)
print(agrupado)
print(agrupado_varias_estadisticas)