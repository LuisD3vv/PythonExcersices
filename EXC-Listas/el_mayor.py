def mayor(lista,buscar="mayor"):
    if not lista:
        return None
    else:
        # Evitar duplicidad de logica
        if buscar == "mayor":
            mayor = lista[0]
            for num in lista:
                if num > mayor:
                    mayor = num
            return mayor
        if buscar == "menor":
            menor = lista[0]
            for num in lista:
                if num < menor:
                    menor = num
            return menor

resultado=  mayor([4,5,6,5,6,10],"menor")
if resultado is None:
    print("La lista esta vacia")
else:
    print(f"Numero mayor en la lista: {resultado}")