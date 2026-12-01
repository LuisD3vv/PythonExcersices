import sys

operacion = sys.argv[1]

if operacion == "potencia":
    acomulador = 1
    base = int(input("Ingresa la base: "))
    exponente = int(input("Ingresa el exponente: ")) # cuantas veces se va a multiplicar ese numero
    for _ in range (exponente):
        acomulador *= base # el valor actual de acomuylador por la base 3x3x3x3 ejem
    print(f"Base {base} Exponente {exponente} Resultado: {acomulador}")
elif operacion == "suma":
    n = int(input("Ingresa N: "))
    suma = 0
    for i in range(1, n +1):
        suma += i
        print(i)
    print(suma)
elif operacion == "factorial":
    n = int(input("Ingresa N: "))
    acomulador = 1
    for i in range(n,0,-1):
        acomulador *= i
    print(f"El factorial de {n} es: {acomulador}")
elif operacion == "finonacci":
    n = int(input("Ingresa N: "))
    # guadrar estado de las dos variables
    a = 0
    b = 0