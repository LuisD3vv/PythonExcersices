numeros = [1,2,3,4,5,5,5,5,4,4,4,3,3,3]

lista = []

for i in range(len(numeros)-1):
    if numeros[i]==numeros[i+1]:
        continue
    else:
        lista.append(numeros[i])

print(numeros[-1]) 
# rescata el ultimo elemento
lista.append(numeros[-1])

print(lista)