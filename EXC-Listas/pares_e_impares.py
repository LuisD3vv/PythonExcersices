
numeros = [12, 7, 4, 9, 16, 3, 8, 21]

pares = []
impares = []

# en este caso es util por la poca complejidad
[pares.append(x) if x % 2 == 0 else impares.append(x) for x in numeros]

print(pares)
print(impares)
