# Un slice fuera de rango devuelve una cadena vacía:

def wrap_text(string,width):
    text = []
    # es el string divido entre width,, con un tamano fijo
    for i in range(0,len(string),width):
        # utilizamos el tamano fijo para mover la ventana
        if string[i:i+width] is None:
            pass
        else:
            text.append(string[i:i+width])
    # una cosa es guardar la cadena, y otra regresar el resultado
    return "\n".join(text)

if __name__ == '__main__':
    string = input()
    width = int(input())
    # al imprimir se espera que se retorne algo que se guarde en una variable
    result = wrap_text(string,width)
    print(result)
# una funcion sin retorno por defecto es None

# un ejemplo de lo mencionado sobre las funciones


def saludo():
    print("Hola")
    # -> None
    
saludo()
print("La funcion no tiene retorno, por lo cual, su valor al tratar de imprimir es None")