from collections import defaultdict

# contar cantidades

inventario = [
    ("Laptop", 12),
    ("Mouse", 35),
    ("Monitor", 8),
    ("Teclado", 20),
    ("Laptop", 5),
    ("Mouse", 10)
]

# debemos de convertir a diccionario para poder trabajar con el
conteo = defaultdict(int)

for producto in inventario:
    nombre,cantidad = producto
    conteo[nombre]+=cantidad

print(dict(conteo))


# conteo de palabras

texto = """
python es genial
python es poderoso
python es divertido
"""

conteo_palabra = {}

for palabra in texto.split():
    conteo_palabra[palabra] = conteo_palabra.get(palabra,0) + 1
    # clave[palabra] = .get(aparcion,0) + 1
print(conteo_palabra)


# Eliminar duplicados  y conservar order


numeros = [4,7,4,1,9,7,2,1,8]
numeros2= []

for n in numeros:
    if n not in numeros2:
        numeros2.append(n)
print(numeros2)