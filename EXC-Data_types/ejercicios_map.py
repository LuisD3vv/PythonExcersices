numeros = list(map(int, input("Numeros: ").split()))

numeros.sort(reverse=True)
print(sum(numeros))


# solo pares


solo_pares = list(map(int, input("Solo pares: ").split()))
pares = [x for x in solo_pares if x % 2 == 0]
print(*pares)
# con strings

print()#  upper puede aplicarse directamente en este caso
nombres = list(map(x.upper, input("Nombres: ").split())) 
print(nombres)


# segundo numero mas pequeno


subcampeon = list(map(int, input("Subcampeon: ").split()))

unicos = set(subcampeon)

unicos.remove(min(unicos))

segundo_menor = min(unicos)
print(segundo_menor)


# ordenar coleccion

subcampeon = list(map(int, input("Para ordenar: ").split()))
subcampeon.sort(reverse=True)
print(subcampeon)


# ejercicio bueno para ciencia de datos


# aqui y usare una lista manual, funcionamiento manual de map

numeros = "10 5 8 3 10 2 8 5"

lista = []

for numero in numeros.split():
    lista.append(int(numero))

unicos = set(lista)
print(unicos)


# que se aprendio?, compresion y filtrado de datos