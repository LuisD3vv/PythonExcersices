def comprimir_string(s:str)-> str:
    # crear grupo y aumentar condador
    anterior = ""
    contador = 0
    grupo_actual = ""

    
    for caracter in s:
        if caracter == anterior:
            contador+=1
            # si ya existe
        
        else:
            # crear si no existe
            anterior = caracter
            grupo_actual =caracter
            contador = 1
            ...
        anterior = caracter
    print(grupo_actual)

if __name__ == "__main__":
    cadena = input("Ingresa un string: ")
    resultado = comprimir_string(cadena)
    print(resultado)
    
# callable si un objeto puede ser llamado por los parentesis