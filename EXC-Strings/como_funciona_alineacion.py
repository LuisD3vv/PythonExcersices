string = "HHH"


# (2*i+1) es para generar numeros impares y lograr crear figuras

# ejercicio 1

print(string.rjust(5))
print(repr(string.rjust(5)))
# H con 4 espacios ----H

# ejercicio 2
print(string.ljust(5))
# HH--- (-) lo tomamos como espacio

# Ejercicio 3

print(string.center(7))
## --HHH--

# Ejercicio 4
print("AA" + "BB")
# AABB

# Ejercicio 5
print("AA".rjust(5) + "BB")
# ---AABB

# Ejercicio 6
print("AA".rjust(5) + "X" + "AA".ljust(5))
# ---AAXAA-- ? center?

# generar figuras

for i in range(6):
    print("*"*i)
# ejercicio 8

for i in range(6):
    print(("*"*(2*i+1)).center(9))

# ejercicio 9
print()

for i in range(3,-1,-1):
    print(("*"*(i*2-1)).center(9))

# replicar logo hackercum el +1 es para agregarle siempre agregar un elemento al loop

thickness = 5

for i in range(thickness):
    print(("H"*(2*i+1)).center(9))

print()
for i in range(3):
    print(("H"*4).center(10))
    
for i in range(2):
    print(("H"*20).center(10))
    
print("H"*0) # no vale nada xd

# basicamente este podria parecer un center

("H"*2).rjust(5) + "H" + ("H"*2).ljust(5)
# ---HH + H + HH--- = ---HHHHH---

# pero no lo es, porque aqui cada cadena esta alineada individualmente

for i in range(5):
    print(("A"*(2*i+1)).center(10))

for i in range(4,0,-1):
    print(("A"*(2*i-1)).center(10))
# zfill para llenar la izqierda con ceros