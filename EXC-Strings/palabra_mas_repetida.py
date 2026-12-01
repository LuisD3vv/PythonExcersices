
def palabra_mas_repetida(texto:str):
    conteo = dict.fromkeys(texto.split(),0)
    
    for palabra in texto.split():
        if palabra in conteo:
            conteo[palabra]+=1
    
    # manejar empate? por posiciones
    
    return max(conteo.items(), key=lambda x:x[1]) # tupla

texto = input("Ingresa una cadena: ")
resultado = palabra_mas_repetida(texto)
palabra,apariciones = resultado
print(f"La palabra con mas apariciones es {palabra} con {apariciones} apariciones.")