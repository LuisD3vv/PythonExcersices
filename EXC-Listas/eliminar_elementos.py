lista = [1,2,3,4,5]

# Eliminar con el conocimiento de que el elemento esta

lista.remove(1) # -> valueError si no esta

# eliminar por indice (o ultimo elemento si no se le pasa parametro)

lista.pop(1) # pop()

# eliminar con del, elemento o lista completa

del lista[2]  # sin el parentesis, eliminaria la lista completa

# Elimiinar por completo la lista / reasignamos de nuevo

lista = [1,2,3,4,5]

lista.clear()

# unir por extend

lista1 = [1,2,3,4,5]
lista2 = [6,7,8,9,10]
lista1.extend(lista2)
print(lista1)

