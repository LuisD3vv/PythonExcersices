# Hecho Por Luis Alejandro Aguilar Soberanes | Ciencia de Datos 3-1

tablero = [
    [2, 8, 3],
    [1, 6, 4],
    [7, 0, 5]
]
objetivo = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]
operadores = ["ARRIBA", "ABAJO", "IZQUIERDA", "DERECHA"]

def aplica(operador, estado: list):
    # crear copias indepoendientes de cada fila (lista)
    copia_estado = [fila[:] for fila in estado]

    fila, columna = (0, 0)  # posicion cero

    # recorrer el tablero con enumerate para obtener indice, elemento
    for indice, elemento in enumerate(estado):
        for indice2, elemento2 in enumerate(elemento):
            if elemento2 == 0:
                fila, columna = (indice, indice2)

    fila_v, columna_v = None, None

    if operador in operadores:
        match operador:
            case "ARRIBA":
                if fila > 0:
                    fila_v, columna_v = fila-1, columna
            case "ABAJO":
                if fila < 2:
                    fila_v, columna_v = fila + 1, columna
            case "IZQUIERDA":
                if columna > 0:
                    fila_v, columna_v = fila, columna-1
            case "DERECHA":
                if columna < 2:
                    fila_v, columna_v = fila, columna+1
    # comprobar si las cordenadas son correctas
    if fila_v is None or columna_v is None:
        return None

    temporal = copia_estado[fila_v][columna_v]
    # cero en vecino
    copia_estado[fila_v][columna_v] = copia_estado[fila][columna]
    copia_estado[fila][columna] = temporal

    return copia_estado


def estado(nodo):
    return nodo["estado"]


def camino(nodo):
    return nodo["camino"]


def heuristica_nodo(nodo):
    return nodo["heuristica"]


def calcular_heuristica(estado):
    distancia_total = 0
    for fila, elemento in enumerate(estado):
        for columna, elemento2 in enumerate(elemento):
            if elemento2 == 0:
                continue
            for fila_obj, elemento_obj in enumerate(objetivo):
                if elemento2 in elemento_obj:
                    columna_obj = elemento_obj.index(elemento2)
                    break
            distancia = abs(fila-fila_obj) + abs(columna-columna_obj)
            distancia_total += distancia

    return distancia_total


nodo_inicial = {
    "estado": tablero,
    "camino": [],
    "heuristica": calcular_heuristica(tablero)
}


def sucesor(nodo, operador):
    tablero = estado(nodo)
    resultado_aplica = aplica(operador, tablero)
    if resultado_aplica is None:
        return None  # "NO-APLICABLE"
    else:
        camino_anterior = camino(nodo)  # usar nodo actual
        nuevo_camino = camino_anterior + [operador]
    nuevo_nodo = {
        "estado": resultado_aplica,
        "camino": nuevo_camino,
        "heuristica": calcular_heuristica(resultado_aplica)
    }
    return nuevo_nodo


def sucesores(nodo):
    sucesores_lista = []
    for oper in operadores:
        nodo_valido = sucesor(nodo, oper)
        if nodo_valido is not None:
            sucesores_lista.append(nodo_valido)
    return sucesores_lista


abiertos = [nodo_inicial]


def imprimir_tablero(tablero):
    for fila in tablero:
        print(" ".join(str(numero) if numero != 0 else " " for numero in fila))
    print("-------------")


visitados = set()


def main():
    while abiertos:
        minimo = abiertos.index(
            min(abiertos, key=lambda x: len(x["camino"]) + x["heuristica"]))
        actual = abiertos.pop(minimo)
        # guadrar el tablero de forma inmutable
        clave = tuple(tuple(fila) for fila in estado(actual))
        if clave in visitados:
            continue
        visitados.add(clave)
        if estado(actual) == objetivo:
            return camino(actual)
        actuales = sucesores(actual)
        for n in actuales:
            abiertos.append(n)
    return visitados


if __name__ == "__main__":
    tablero_actual = tablero

    print("Tablero incial")
    imprimir_tablero(tablero)

    resultado = main()
    for movimiento in resultado:
        tablero_actual = aplica(movimiento, tablero_actual)
        print("Movimiento:", movimiento)
        imprimir_tablero(tablero_actual)
    print(f"Movimientos: {resultado}")
    print("Abiertos")
    for abir in abiertos:
        print(abir)
    print("Estados Cerrados (visitados)")
    for cerr in visitados:
        print(cerr)
