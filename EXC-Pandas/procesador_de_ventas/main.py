from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine(
    "mysql+pymysql://LuisPruebas:sabina@localhost:3306/sistema_inventario")


if __name__ == "__main__":
    consulta = text("""
    select p.id,p.precio,dv.cantidad
    from productos p
    join detalle_venta  dv
    on  dv.id = p.id;
    """)
    with engine.connect() as connnection:
        datos = pd.read_sql(consulta, connnection)
        print(datos)
