from sys import argv

def par_impar(lista):
    if lista:
        impares = []
        pares = []
        for x in lista:
            if x % 2 == 0:
                pares.append(x)
            else:
                impares.append(x)
    else:
        return "No se recibio lista"
    return pares, impares


def contar_frecuencias_y_mas(lista):
    
    # Separar por pasos logicos alv
    
    frecuencia = {}
    unicos = []
    frec_compartida = []

    for i in lista:
        if i not in frecuencia:
            # el error fue no agregarle i al momento de crear la lista
            frecuencia[i] = 1
        else:
            frecuencia[i] += 1

    _, maxima_frecuencia = max(
    frecuencia.items(), key=lambda x: x[1]
    )

    for c, v in frecuencia.items():
        print(f"clave={c}, valor={v}")
        if v == 1:
            unicos.append(c)
        if v == maxima_frecuencia:
                frec_compartida.append(c)
        par, impar = par_impar(lista)
    
        # si todo sale bien
    return {
        "frecuencias": frecuencia,
        "moda_compartida": frec_compartida,
        "numeros_unicos": unicos,
        "pares_impares": {
            "n_pares": par,
            "n_impares": impar
        },
        "Estadisticas": {
            "suma": round(sum(lista), 2),
            "promedio": round(sum(lista)/len(lista), 3),
            "mayor": max(lista),
            "menor": min(lista)
        }
    }


numeros = map(int,argv[1:])
mapeado = list(numeros)
if not mapeado:
    print("lista vacia")
else:
    resultado = contar_frecuencias_y_mas(mapeado)
    for i in resultado.items():
        print(i)
