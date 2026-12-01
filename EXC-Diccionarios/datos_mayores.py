# max(key=tal)

# max(correos.items(), key=lambda x: x[1])


ventas = {
    "enero":1200,
    "febrero":1500,
    "marzo":900,
    "abril":2200,
    "mayo":5000
}


# X[0] -> clave  y [1] -> valores
mes_con_mayor_venta = max(ventas.items(),key=lambda x: x[1])
mes_con_menor_venta = min(ventas.items(),key=lambda x: x[1])

mes, venta = mes_con_mayor_venta
print(f"mes con mayor venta {mes} venta: ${venta}")

mes, venta = mes_con_menor_venta
print(f"mes con menor venta {mes} venta: ${venta}")

suma = sum(ventas.values())

print(f"Promedio: ${suma / len(ventas):.2f}")
print(f"Total: ${suma}")


# generar otro diccionario dado 

alumnos = {
    "Ana":[90,80,100],
    "Luis":[70,65,85],
    "Pedro":[100,100,95]
}
promedios = {}

for alumno in alumnos.items():
    nombre,calificaciones = alumno
    prom_alumno = 0
    suma = 0
    for calificacion in calificaciones:
        suma+=calificacion
    prom_alumno = suma / len(calificaciones)
    promedios[nombre]= prom_alumno
    
for nombre,promedio in promedios.items():
    print(f"Nombre: {nombre} {promedio:.2f}")