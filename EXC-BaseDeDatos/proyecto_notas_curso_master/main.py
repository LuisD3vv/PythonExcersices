from usuarios import acciones
"""
    Proyecto Python y Mysql:
    - Abrir asistente
    - Login o registro
    
    login:
        identificar al usuario con sus credenciales
    registro:
        crear un usuario
    - crear notas

"""

print("""
Acciones:
    - registro
    - login
""")

hazEl = acciones.Acciones()
accion = input("Que quieres hacer?: ")

if accion == "registro":
    hazEl.registro()
elif accion == "login":
    hazEl.login()