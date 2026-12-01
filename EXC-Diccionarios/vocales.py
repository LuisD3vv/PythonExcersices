def contar_vocales(texto):
    # crear diccionario con claves predefinidad y eel mimso valor para todas
    
    # iterable,valor por defecto
    # un string es un iterable
    apariciones = dict.fromkeys("aeiou",0)
    vocales = "aeiou"
    
    for letra in texto.lower():
        if letra in vocales:
            apariciones[letra]+=1

    return apariciones

resultado = contar_vocales("Luisitoo aeiou")
print(resultado)