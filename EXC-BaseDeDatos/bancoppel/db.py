import sqlite3
from pathlib import Path
from contextlib import contextmanager

BASE = Path(__file__).resolve().parent
file = "bancoppel.db"
database = BASE / file


@contextmanager
def cargar_db():
    '''base de datos generador
    '''
    con = None
    try:
        con = sqlite3.connect(database)
        # funcion generadora que mantiene la conexion abierta solo cuando se pide
        yield con
    except sqlite3.Error as e:
        # error en tiempo de ejecucion
        raise RuntimeError(f"Error: {e}")
    finally:
        if con:
            con.close()

def crear_tablas():
    with sqlite3.connect(database) as con:
        cur = con.cursor()
    # tabla cuentas
        cur.execute(
        """
        create table if not exists cuentas (
            id_cuenta integer primary key,
            nombre varchar(30),
            apellido_paterno varchar(30) not null,
            apellido_materno varchar(30) null,
            capital numeric(12,2),
            correo varchar(30) unique not null
        )
        """
        )
        con.commit()
    # tabla movimientos
        cur.execute(
        """
        create table if not exists movimientos  (
        id_movimiento integer primary key,
        tipo char(1) check (tipo in ('D','R') ),
        cantidad numeric (12,2),
        fecha_movimiento DATETIME default current_time, -- el error estaba en usar una funcion que llevaba comillas dentro del sql

        id_cuenta int,
        foreign key (id_cuenta) references cuentas(id_cuenta)
        on delete cascade
        on update cascade
        )
        """
        )

def triggers():
    with sqlite3.connect(database) as con:
        cur = con.cursor()
        # trigger deposito incial 'bono'
        cur.execute("""
            CREATE TRIGGER IF NOT EXISTS deposito_inicial
            AFTER INSERT on cuentas
            BEGIN
                UPDATE cuentas
                SET capital = capital + 5000
                WHERE id_cuenta = NEW.id_cuenta;
            END;

            """)
        cur.execute("""
            CREATE TRIGGER IF NOT EXISTS deposito
            AFTER INSERT ON movimientos

            WHEN NEW.tipo = 'D'

            BEGIN
                UPDATE cuentas
                SET capital = capital + NEW.cantidad
                WHERE id_cuenta = NEW.id_cuenta;

            END;

            """)
            # sqlite no lleva update table aunque creo que tampoco postgres
        cur.execute("""
            CREATE TRIGGER IF NOT EXISTS retiro
            AFTER INSERT ON movimientos

            WHEN NEW.tipo = 'R'

            BEGIN

                UPDATE cuentas
                SET capital = capital - NEW.cantidad
                WHERE id_cuenta = NEW.id_cuenta;

            END;

            """)


crear_tablas()
triggers()