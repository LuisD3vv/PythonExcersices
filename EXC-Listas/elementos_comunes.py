from collections import defaultdict
from random import randint
lista1 = []
lista2 = []

for i in range(1,100):
    lista1.append(randint(0,i))
    lista2.append(randint(0,i))

interseccion = []

contador = 0
for i,j in zip(lista1,lista2):    
    if i == j:
        contador+=1
        interseccion.append(i)

print(contador)
print(interseccion)

conteo_de_apariciones = defaultdict(int)

for i in lista1:
    conteo_de_apariciones[i]+=1
print(dict(conteo_de_apariciones))


mas_apariciones = max(conteo_de_apariciones.items(),key=lambda x: x[1])
numero,conteo = mas_apariciones
print(f"Aparece mas el {numero} con {conteo} apariciones.")