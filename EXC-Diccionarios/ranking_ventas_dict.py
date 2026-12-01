# teniendo la siguiente informacion
def ranking_ventas(ventas):
    resumen = {
        "mayor":[],
        "menor":[],
        "promedio":0
    }
    mayor_inicial = ventas["Ana"]
    menor_inicial = ventas["Luis"]
    mayor = []
    menor = []
    suma = 0
    
    for key,value in ventas.items():
        suma += value
        if value > mayor_inicial:
            # limpiar la lista anterior por el nuevo campeon
            mayor.clear()
            mayor.append(key)
            mayor_inicial = value
        
        # si es igual se agrega
        elif value == mayor_inicial:
            mayor.append(key)

        elif value < menor_inicial:
            # limpiar la lista anterior
            menor.clear()
            menor.append(key)
            menor_inicial = value

    promedio = suma /  len(ventas)
    resumen["mayor"] = mayor
    resumen["menor"] = menor
    resumen["promedio"] = promedio
    
    return resumen

ventas = {
    "Luis": 300,
    "Ana": 820,
    "Pedro": 120,
    "Carlos": 450,
    "Martha": 820
}

ventas["Eduardo"] = 820
resultado = ranking_ventas(ventas)
print(resultado)


"""
debe regresar lo siguiente
{
    "mayor": ["Ana", "Martha"],
    "menor": ["Pedro"],
    "promedio": 512
}
"""