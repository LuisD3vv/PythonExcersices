import datetime
import sys
import os

# Mejorar con rich o usar en el otro proyecto

biblioteca = {
    "Clean Code": {
        "autor": "Robert Martin",
        "copias": 4,
        
    },
    "Python Crash Course": {
        "autor": "Eric Matthes",
        "copias": 2
    }
}

class Libro:
    def validar_cadena(self,tipo):
        match tipo:
            case 't':
                while True:
                    print("introduce el titulo: ")
                    titulo = input(">> ")
                    if not titulo.strip():
                        print("El titulo no puede estar vacio")
                    else:
                        return titulo
            case 'a':
                while True:
                    print("introduce el nombre del autor: ")
                    nombre = input(">> ")
                    if not nombre.strip():
                        print("El nombre no puede estar vacio")
                    else:
                        return nombre
            case 'c':
                while True:
                    print("introduce la cantidad de paginas: ")
                    try:
                        copias = int(input(">> "))
                        if copias <= 0:
                            print("Ingresa una cantidad valida de copias")
                        else:
                            return copias
                    except ValueError:
                        print("Las copias deben ser numericas")
    
    def agregar_libro(self):
        print("-------------------")
        titulo = self.validar_cadena('t')
        autor =  self.validar_cadena('a')        
        copias = self.validar_cadena('c')
        print("-------------------")

        if titulo in biblioteca:
            print("El libro ya se encuentra en la coleccion, se agrego una copia.")
            biblioteca[titulo]["copias"] +=copias
        else:
            print("Se agrego el libro correctamente.")
            biblioteca[titulo]= {autor,copias} # creamos el libro anidado con sus detalles

    def buscar_libro(self):
        print("------ Menu de Busqueda ------")
        print("Que libro estas buscando? ")
        busqueda = input(">> ")
        
        if not busqueda.strip():
            print("viejo viejo, la cadena esta vacia.")
            return None
        else:
            # primero buscamos y luego imprimimros, asi ahorramos duplicar prints.
            for libro ,detalles in biblioteca.items():
                if libro == busqueda:
                    print(f"Aqui tienes los detalles de {busqueda}")
                    print(detalles)
                    return None
                else:
                    print("No encontramos tu libro :( ")

    
    def prestar_libro(self):
        #  módulo.clase.método().
        fecha_actual = datetime.datetime.now()
        
        # 2. Creamos el intervalo de 5 días
        cinco_dias = datetime.timedelta(days=5)

        # 3. Sumamos el intervalo a la fecha, aqui el objeto ya es time delta
        plazo = fecha_actual + cinco_dias
        # Solo es restar una copia
        print("------ Menu de solicitud de prestamo ------")
        print("Que libro estas buscando? ")
        prestamo = input(">> ")
        
        if not prestamo.strip():
            print("viejo viejo, la cadena esta vacia.")
        else:
            # primero buscamos y luego imprimimros, asi ahorramos duplicar prints.
            for libro ,detalles in biblioteca.items():
                if libro == prestamo:
                    if detalles["copias"] <= 0:
                        print("Actualmente no contamos con copias de este ejemplar.")
                        return None
                    else:
                        print(f"""
                        Listo!, prestamo realizado
                        Libro: {libro}
                        Autor: {detalles["autor"]}
                        Fecha de prestamo: {fecha_actual.strftime("%d-%m-%y")}
                        Fecha Final {plazo.strftime("%d-%m-%y")}
                        """)
                        detalles["copias"] -=1
                        return None
                else:
                    print("No encontramos tu libro :( ")
    
    def devolver_libro(self):
        print("------ Menu de solicitud de prestamo ------")
        print("Que libro vas a regresar? ")
        prestamo = input(">> ")
        if not prestamo.strip():
            print("viejo viejo, la cadena esta vacia.")
            return None
        else:
            for libro ,detalles in biblioteca.items():
                if libro == prestamo:
                    print("Gracias Por devolver el libro!!.")
                    detalles["copias"] +=1
                    return None
                else:
                    print("No encontramos tu libro :( ")
    
    def mostrar_libros(self):
        print("---- Libros disponibles ----")
        for libro,detalles in biblioteca.items():
            print(f"Titulo: {libro}")
            print(f" Autor: {detalles["autor"]}\nCopias en stock: {detalles["copias"]}")
            print("-"*29)

def menu():
    # forma moderna de limpiar la terminal.
    
    os.system('cls' if os.name == 'nt' else 'clear')
    
    OPCIONES_VALIDAS = ["agregar","buscar","prestar","devolver","mostrar","salir","1","2","3","4","5","6"]
    modelo = Libro()
    while True:
        for libro,detalles in biblioteca.items():
            print("*"*29)
            print(f"Titulo: {libro}")
            print(f"Autor: {detalles["autor"]}\nCopias: {detalles["copias"]}")
        print("""
            Escribe el numero o la Accion.
            
            1). Agregar Libro / agregar
            2). Buscar Libro / buscar
            3). Prestar Libro / prestar
            4). Devolver Libro / devolver
            5). Mostrar Biblioteca / mostrar
            6). Salir
        """)
        eleccion  = input(">> ")
        if eleccion in OPCIONES_VALIDAS:
            match eleccion:
                case "agregar" | "1":
                    modelo.agregar_libro()
                case "buscar" |  "2":
                    modelo.buscar_libro()
                case "prestar" | "3":
                    modelo.prestar_libro()
                case "devolver" | "4":
                    modelo.devolver_libro()
                case "mostrar" | "5":
                    modelo.mostrar_libros()
                case "salir" | "6":
                    exit()
        else:
            print("La opcion no esta disponible.")
    sys.exit()

if __name__== '__main__':
    menu()
    print(biblioteca)