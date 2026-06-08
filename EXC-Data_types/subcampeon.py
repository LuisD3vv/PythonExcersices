def subcampeon():
    no_puntajes = 5
    arr = list(map(int, input().split())) 
    '''
    Funciona bastante interesante, se escribe una cadena completa
    "1 2 3 44 55 66 74", split la divide y se convierte en una lista,["1","2"] y asi,
    luego cada elemento se transforma en un entero.

    se realiza un loop implicito por parte de python
    '''
    
    quitar_repetidos = set(arr)

    quitar_repetidos.remove(max(quitar_repetidos)) # quita al maximo real

    sub = max(quitar_repetidos) # ahora queda el subcampeon
    print(sub)

subcampeon()