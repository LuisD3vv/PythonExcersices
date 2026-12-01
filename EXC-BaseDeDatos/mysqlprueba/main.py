import mysql.connector # modulo conector para usar mysql
from contextlib import closing # para el with pero aqui no se uso pero que interesante
# conexion simple con mysql mediante mysql.connect()

def crear_conexion():
    try:
        # crear conexion, igual podemos usar with mysql.connect(params) as conexion:
        return mysql.connector.connect(
            host="localhost",       # o la IP de tu servidor
            user="nodeuser",      # por ejemplo: root
            password="123456", # tu contraseña de MySQL
            database="ejercicios rank") # similar a usar use bd en sql
    except mysql.connector.Error as error:
        print(f"ocurrio un error: {error}")
        return None

# Mi error fue pasar el cursor en lugar de la conexion
# de tal forma que perdia el contexto y se perdia el control
def buscar_por_id(conexion,empleado_id):
    query = "select * from empleados where empleado_id = %s" # placeholder en mysql
    try:
        cursor  = conexion.cursor()
        cursor.execute(query,(empleado_id,))
        encontrado = cursor.fetchone()
        
        cursor.close()
        return encontrado

    except mysql.connector.Error as error:
        print(f"ocurrio un error: {error}")
        return []

def contar_empleados(conexion):
    query = "select count(*) from empleados"
    
    try:
        cursor = conexion.cursor()
        cursor.execute(query)
        filas = cursor.fetchall()
        cursor.close()
        return filas[0][0] # sacar de la lista, y de la tupla al mismo tiempo
    
    except mysql.connector.Error as error:
        print(f"ocurrio un error: {error}")
        return []
    
def registrar_empleado(conexion,datos=()):
    query = "insert into empleados values(%s,%s,%s,%s)"
    try:
        cursor = conexion.cursor()
        cursor.execute(query,datos)
        conexion.commit()
    except mysql.connector.Error as error:
        print(f"ocurrio un error: {error}")
        return []

# util para hacer pruebas, ya que estas funciones solo se ejecutan si 
# el sctip es el principal y no es importado
if __name__ == "__main__":
    # main() por convencion logica de arranque
    mi_conexion = crear_conexion()
    
    if mi_conexion is not None and mi_conexion.is_connected():
        
        empleado_id = int(input(">> "))    
        encontrado = buscar_por_id(mi_conexion,empleado_id)
        
        if encontrado:
            print(f"Datos del empleado con id {empleado_id}")
            empleado_id,nombre,dept_id,salario = encontrado
            print(f"{empleado_id} - {nombre} - {dept_id} - {salario}")
        else:
            print("empleado no encontrado")

        resultado = contar_empleados(mi_conexion)
        if resultado:
            print(f"Hay {resultado} empleados registrados")
        else:
            print("No hay empleados registrados")
        
        while True:
            print("Elige")
            print("1. Registrar Usuario 2.Salir")
            try:
                op = int(input(">> "))
                match op:
                    case 1:
                        id_empleado,nombre, depto,salario = input().split()
                        print("nuevo empleado")
                        registrar_empleado(mi_conexion,(id_empleado,nombre,depto,salario))
                    case 2:
                        break
                    case _:
                        print("opcion invalida")
            except ValueError:
                print("La opcion debe ser numerica")
        mi_conexion.close()
        print("Se cerro la conexion al finalizar el programa.")