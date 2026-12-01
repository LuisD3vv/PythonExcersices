import sys

def contar_caracteres(cadena: str) -> dict:
    cadena = list(cadena)
    frecuencia = {}
    
    for i in range(len(cadena)):      
        if cadena[i] not in frecuencia:
            # el error fue no agregarle i al momento de crear la lista
            frecuencia[cadena[i]] = 1
        else:
            frecuencia[cadena[i]]+=1
    return frecuencia

# el error key 4 es cuando no existe la clave en el dict
resultado = contar_caracteres(sys.argv[1])
print(resultado)