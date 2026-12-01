import sys

print("Una cosa es invertir los elementos de la lista, y otro voltear los elementos en si.")

def es_palindromo(cadena:list)->bool:
    # unimos sin espacios para recrear el string
    original = "".join(cadena).lower()
    # volteamos el orden correcto de las palabrass y ahora si comparamos
    reversa = original[::-1] # puede llegar a voltar el orden de la lista pero no voltea las palabras
    return original == reversa # expresion

cadena = []

for i,palabra in enumerate(sys.argv):
    if i == 0:
        continue
    cadena.append(palabra)

# pasamos una lista,  que es una palabra separada por espacios    
resultado = es_palindromo(cadena)

if resultado:
    print(f"La palabra {" ".join(cadena)} es palindroma")
else:
    print(f"La palabra {" ".join(cadena)} no es palindroma")
    
