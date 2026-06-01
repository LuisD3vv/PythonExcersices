import random

def analizar_lista(numeros):
    suma = 0
    pares = 0
    promedio = 0
    menor = numeros[0]
    mayor = numeros[0]

    for i in numeros:
        suma += i
        if i %2==0:
            pares+=1
        if i > mayor:
            mayor = i

    for i in numeros:
        if i < menor:
            menor = i
    promedio = suma / len(numeros)

    return (menor,mayor,promedio,pares)


lista = []
cantidad_numeros = 10

def numeros_aleatorios():
    lista.append(random.randint(1,999))

i=0
while i<cantidad_numeros:
    numeros_aleatorios()
    i+=1

respuesta = analizar_lista(lista)

print(lista)
print(f"Numero menor: {respuesta[0]}")
print(f"Numero mayor: {respuesta[1]}")
print(f"Promedio: {respuesta[2]}")
print(f"Cantidad de numeros pares: {respuesta[3]}")

# Genera un número PAR entre 0 y 100 (0, 2, 4... 98) interesante.. usando el parametro step.
print(random.randrange(0, 100, 2))

menor = min(lista)
mayor = max(lista)

print(mayor)