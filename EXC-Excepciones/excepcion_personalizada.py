try:
    nombre = input("Nombre: ")

    edad = int(input("Edad: "))

    if edad < 5 or edad > 110:
        raise ValueError("La edad no es real.")
    elif len(nombre) <= 1:
        raise ValueError("el nombre debe ser mas largo.")
    else:
        print(f"Bienvenido {nombre}")
# capturar el error que se lanzo arriba con raise
except ValueError:
    print("Introduce los datos correctamente")
except Exception as e:
    print(f"Existe un error {e}")