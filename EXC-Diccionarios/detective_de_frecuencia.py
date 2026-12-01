def detectar_apariciones(lista):
    frecuencia = {}

    for i in range(len(lista)):
        if lista[i] not in frecuencia:
            # el error fue no agregarle i al momento de crear la lista
            frecuencia[lista[i]] = 1
        else:
            frecuencia[lista[i]] += 1

    unicos = []

    for c, v in frecuencia.items():
        if v == 1:
            unicos.append(c)
    mas_frecuente = max(frecuencia.items(), key=lambda x: x[1])

    return {
        "frecuencia": frecuencia,
        "mas_frecuente": mas_frecuente,
        "unicos": unicos
    }


numeros = [4, 7, 4, 2, 7, 9, 2, 4, 9, 7, 7, 2, 5, 5, 5, 1,11,12,34]
print(detectar_apariciones(numeros))
