from django.shortcuts import render

def inicio(request):
    # request.post es un diccionario especial
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        edad = request.POST.get("edad")
        if int(edad) < 0:
            print("La edad debe ser mayor")

        correo = request.POST.get("correo")
        print(nombre)
        print(edad)
        print(correo)
    return render(request, "base/login.html")


def contacto(request):
    return render(request,'base/contacto.html')
    