import sys

# Luis Alejandro Aguilar Soberanes | Ciencia de Datos 3-1

"""
        consigna:
        Escriba un programa en Python para eliminar duplicados consecutivos de una lista determinada
"""

def sin_duplicados(numeros:list):
    sub_lista = []
    # iterar -1 elemetnos para no salirnos del rango
    for i in range(len(numeros)-1):
        # si el elemento siguiente es igual al actual no agregar
        
        if numeros[i] == numeros[i+1]:
            # no contemplar
            continue
            
        else:
            # agregar elementos "unicos"
            sub_lista.append(numeros[i])
    # agregar el ultimo elemento de la lista que no se conto en el loop, de igual forma ya se comprobo
    if numeros:
        sub_lista.append(numeros[-1]) # agregar
    return sub_lista

lista_numeros = sys.argv[1:]

res = sin_duplicados(lista_numeros)
print(*res)