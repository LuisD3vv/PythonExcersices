import sqlite3
from db import cargar_db
from rich.console import Console
from rich.table import Table
from rich import print
import re
from os import system
from time import sleep


db = "bancoppel.db"

def validar_nombre():
    while True:
        nombre = input("Ingresa el nombre: ")
        if not isinstance(nombre,str) or not nombre.strip():
            print("[red] El nombre no debe estar vacio [/red]")
            continue
        else:
            return nombre.strip()

def validar_apellido():
    while True:
        apellido = input("Escribe el apellido: ")
        if not isinstance(apellido,str) or not apellido.strip():
            print("[red] El apellido no debe estar vacio [/red]")
            continue
        else:
            return apellido.strip()
def validar_correo():
    while True:
        patron = re.compile(r'(\w+)((\.\w+)*)@(\w+)((\.\w+)+)') # SEPARADO POR GRUPOS
        correo = input("Ingresa el correo: ")
        if not re.search(patron,correo):
            print("formato de correo incorrecto.")
            continue
        else:
            return correo.strip()

class Banco:
    '''funciones que comparten logica y comportamientos'''
    def crear_cuenta(self):
        print("[blue] Aperturar cuenta [/blue]")
        with cargar_db() as con:
            cur = con.cursor()
            print("Nombre: ")
            nombre = validar_nombre()
            print("Apellido: ")
            apellido = validar_apellido()
            print("Correo: ")
            correo = validar_correo()
            cur.execute("""
                insert into cuentas(nombre,apellido_paterno,apellido_materno,capital,correo)
                values(?,?,?,?,?)
            """,(nombre,apellido,None,0,correo))
            # None en Python → SQLite lo guarda como NULL, solo valores no definidos en el insert son default.
            con.commit()
            # verificar creacion
            verificacion = cur.execute("""select id_cuenta from cuentas where nombre = ?""",(nombre,))
            consulta = verificacion.fetchone()
            if consulta:
                print("Insercion exitosa")
            else:
                print("hubo un error al insertar la cuenta")
                # aqui se lanzaria el trigger mierdero

    def impresion_datos_consulta(verificacion):
        # el error fue crear la tabla globalmente, entonces al ponerla interna dentro de la funcion, se crea nuevamente limpiando el estado anterior.
        console = Console()
        tabla = Table(title="Informacion bancaria")
        cuenta_id,nombre,apellido,capital,correo = verificacion
        print(f"Datos de la cuenta con id: {cuenta_id}")
        tabla.add_column(f"Cliente: {nombre}")
        tabla.add_row(f"Nombre: {nombre}")
        tabla.add_row(f"Apellido: {apellido}")
        tabla.add_row(f"Capital: ${capital}")
        tabla.add_row(f"Correo {correo}")
        console.print(tabla)
        input("presione enter para continuar...")
        
    def consulta_datos_querys(self,*args):
        mov = Banco
        consulta = ""
        with cargar_db() as con:
            cur = con.cursor()

            # separar consulta(query), de los datos, los datos deben de pasarse en un iterable
            if args[0] == "id":
                consulta = "select id_cuenta,nombre,apellido_paterno,capital,correo from  cuentas where id_cuenta = ?",(args[1],)
            elif args[0] == "n":
                consulta = "select id_cuenta,nombre,apellido_paterno,capital,correo from cuentas where nombre = ? and apellido_paterno = ?",(args[1],args[2])
            if consulta == None:
                print("[red]CONSULTA INVALIDA[/red]")
                return
            query,argumentos = consulta
            verificacion = cur.execute(query,argumentos).fetchone()

            if verificacion:
                mov.impresion_datos_consulta(verificacion)
            else:
                print("datos de cuenta no encontrados.")
                return None

    def consultar_saldo(self):
        print("[blue] Consultar detalle saldo [/blue]")
        mov = Banco()
        print("Como deseas realizar la busqueda?: ")
        print("Opciones: ")
        print("1) Nombre")
        print("2) Numero de cuenta")
        while True:
            try:
                opcion = int(input(">> "))
                if opcion == 1:
                    print("Busqueda por nombre: ")
                    nom = validar_nombre()
                    ape = validar_apellido()
                    mov.consulta_datos_querys('n',nom,ape)
                elif opcion == 2:
                    cuenta_id = mov.validar_cuenta_movimiento()
                    mov.consulta_datos_querys('id',cuenta_id)
            except ValueError:
                print("[red]opcion no numerica[/red]")


    def eliminar_cuenta(self):
        mov = Banco()
        print("[blue] Eliminar cuenta [/blue]")
        id_cuenta = mov.validar_cuenta_movimiento()
        print(f"Deseas eliminar la cuenta con id: {id_cuenta}? (si-no)")
        res = input(">> ")
        if res == "si":
            with cargar_db() as con:
                cur = con.cursor()
                consulta = cur.execute("""delete from cuentas where id_cuenta = ?""",(id_cuenta,))
                con.commit() # confirmar eliminacion manualmente
                if consulta.rowcount > 0:
                    print(f"Se ha eliminado la cuenta con id {id_cuenta}")
                else:
                    print("Ha ocurrido un error al eliminar la cuenta.")
        else:
            return None
    
    def validar_cuenta_movimiento(self):
        mov = Banco()
        while True:
            print("Ingrese el id de la cuenta: ")
            try: 
                id_cuenta = int(input(">> "))
                with cargar_db() as con:
                    cur = con.cursor()
                    verificacion = cur.execute("""select id_cuenta from cuentas where id_cuenta = ?""",(id_cuenta,))
                    consulta = verificacion.fetchone()
                    if consulta:
                        return id_cuenta
                    else:
                        print("cuenta no encontrada")
            except ValueError:
                print("[red] el id debe ser un numero [/red]")


    def validar_capital_cuenta(self,id_cuenta):        
        if id_cuenta > 0:
            with cargar_db() as con:
                cur = con.cursor()
                cur.execute("""select capital from cuentas where id_cuenta = ?""",(id_cuenta,))
                capital_actual = cur.fetchone()
                if capital_actual:
                    return capital_actual[0]


    def registrar_movimiento_cuenta(self,cantidad,cuenta_id,tipo):
        with cargar_db() as con:
            cur = con.cursor()
            # Aqui se lanza el trigger
            if tipo in ('D','R'):
                cur.execute("""
                INSERT INTO movimientos(id_cuenta,tipo,cantidad)
                VALUES(?,?,?);
                """,(cuenta_id,tipo,cantidad))
                con.commit()

    def validar_movimiento(self,tipo):
        mov = Banco()
        id_cuenta = mov.validar_cuenta_movimiento() # id cuenta
        if tipo == 'D':
            print("[blue] Depositar [/blue]")
            while True:
                capital = mov.validar_capital_cuenta(id_cuenta)
                try:
                    print(f"Monto actual: ${capital}")
                    print("Ingrese el monto a depositar: ")
                    cantidad = int(input(">> "))
                    if cantidad < 0:
                        print("La cantidad debe ser mayor a cero")
                    mov.registrar_movimiento_cuenta(cantidad,id_cuenta,'D')
                except ValueError:
                    print("[red]la cantidad debe ser numerica[/red]")
        if tipo == 'R':
            print("[blue] Retirar [/blue]")
            while True:
                capital = mov.validar_capital_cuenta(id_cuenta)
                try:
                    print(f"Monto actual: ${capital}")
                    print("Ingrese el monto a retirar: ")
                    cantidad = int(input(">> "))
                    if cantidad < 0:
                        print("[red]La cantidad debe ser mayor a cero[/red]")
                        return None
                    if cantidad > capital:
                        print(f"No puedes retirar mas de lo disponible en tu cuenta: ${capital}")
                        return None
                    mov.registrar_movimiento_cuenta(cantidad,id_cuenta,'R')
                except ValueError:
                    print("[red]la cantidad debe ser numerica[/red]")
