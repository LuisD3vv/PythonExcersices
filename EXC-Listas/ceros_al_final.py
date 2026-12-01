def recorrer_ceros(lista:list):
    numeros = []
    ceros = []    
    [ceros.append(n) if n == 0 else numeros.append(n) for n in lista]
    # crea una nueva lista de ambas listas desempaquetadas\
    """
    for n in lista:
    if n == 0:
        ceros.append(n)
    else:
        numeros.append(n)
    """
    return [*numeros,*ceros]

numeros = [0,5,0,3,8,0,2,0,7]
resultado = recorrer_ceros(numeros)
print(resultado)

