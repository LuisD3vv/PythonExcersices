# Luis Alejandro Aguilar Soberanes | Grupo 3-1
import sys

def reemplazo(s):
    conteo = dict.fromkeys(s,0)
    nuevo_string = list(s)
    for indice, letra in enumerate(s):
        if letra in conteo:
            conteo[letra]+=1
        if conteo[letra] > 1:
            nuevo_string[indice] = "@"
    return "".join(nuevo_string)
try:
    cadena = sys.argv[1]
except IndexError as e:
    print("Por Favor ingresa una cadena valida.")
    print(f"error: {e}")
else:
    resultado = reemplazo(cadena)
    print(resultado)