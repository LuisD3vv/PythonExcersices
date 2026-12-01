calificaciones = [10,7,9,5,8,6,10]

min_calificacion = min(calificaciones)
max_calificacion = max(calificaciones)


a = 0
r = 0
prom = sum(calificaciones) / len(calificaciones)

for i in calificaciones:
    if i >= 6:
        a += 1
    else:
        r+=1

print(f"Promedio grupal: {prom:.2f}")
print(f"Calificacion Maxima {max_calificacion}")
print(f"Calificacion min {min_calificacion}")
print(f"Cuantos aprobaron {a}")
print(f"Cuantos reprobaron {r}")
