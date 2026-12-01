if __name__ == '__main__':
    methods = ["isalnum","isalpha","isdigit","islower","isupper"]
    s = input().strip()
    for i in range(0,len(methods)):
        ''' getattr obtiene un atributo o método de un objeto usando un nombre que está guardado en una cadena (string).
            si se llama sin parentesis solo devolvera la referencia al metodo en memoria
            tambien puedes obtener atributos de colecciones de datos, funciones y cualquier cosa parte de un objeto
        '''
        if any(getattr(c,methods[i])() for c in s):
            print(True)
        else:
            print(False)

    # for i in range(0,len(methods)):
    #     string = f"{s}.{methods[i]}()"
    #     mecos = getattr(s,methods[i]) # guarda una referencia al metodo y no al
    #     print(mecos())