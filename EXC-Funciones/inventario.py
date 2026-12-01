inventario = {
    "manzana":10,
    "pera":5
}

# no veo utilidad de pasarle el inventario por parametro si ya lo
# tenemos directamente
def agregar_producto(inventario,nombre,cantidad):
    if nombre in inventario:
        # lo que ya tiene mas lo nuevo si ya existe
        # inventario[nombre] +=cantidad
        inventario[nombre] = inventario.get(nombre,0) + cantidad
        
    else:
        # si no existe, crea esa clave de forma automatica
        inventario[nombre] = cantidad


agregar_producto(inventario,"pera",5)
agregar_producto(inventario,"limon",6)
agregar_producto(inventario,"pera",5)


print(inventario)