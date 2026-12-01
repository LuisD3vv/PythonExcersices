# Hecho por Luis Alejandro Aguilar Soberanes | Ciencia de datos UAS 3-1

from collections import deque

def resolver_jarras():
    capacidad_a = 4
    capacidad_b = 3

    inicial = (0, 0)

    cola = deque([inicial])
    visitados = {inicial}
    padres = {inicial: None}

    while cola:
        estado = cola.popleft()
        a, b = estado

        if a == 2 or b == 2:
            camino = []

            while estado is not None:
                camino.append(estado)
                estado = padres[estado]

            camino.reverse()
            return camino

        siguientes = [
            (capacidad_a, b),  
            (a, capacidad_b),  
            (0, b),            
            (a, 0),            
            # LLenar B de A 
            (a - min(a, capacidad_b - b),
            b + min(a, capacidad_b - b)),
            # LLenar A de B
            (a + min(b, capacidad_a - a),
            b - min(b, capacidad_a - a))
        ]

        for nuevo_estado in siguientes:
            if nuevo_estado not in visitados:
                visitados.add(nuevo_estado)
                padres[nuevo_estado] = (a, b)
                cola.append(nuevo_estado)

    return None


solucion = resolver_jarras()

if solucion:
    print("Solución encontrada:")
    for paso, estado in enumerate(solucion):
        print(f"Paso {paso}: {estado}")
else:
    print("No se encontró una solución.")