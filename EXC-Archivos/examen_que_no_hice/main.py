import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

archivo_entrada = sys.argv[1]
archivo_salida = "estadisticas.txt"

suma = 0
cantidad_estudiantes  =0
estudiantes= []
mayores_al_promedio = []
# contar estudiantes y sumar puntajes
with open(archivo_entrada,"r",encoding="UTF-8") as file:
    next(file)
    for estudiante in file.readlines():
        nombre,fecha,puntaje = estudiante.strip().split(",")
        suma+=float(puntaje)
        cantidad_estudiantes+=1
        estudiantes.append((nombre,fecha,puntaje))
    # regresar cursor al inicio del objeto file
    file.seek(0)
    next(file)
    promedio_general = suma / cantidad_estudiantes
    print(f"Estudiantes por arriba del promedio: {round(promedio_general,3)}")
    for estudiante in file.readlines():
            nombre,fecha,puntaje = estudiante.strip().split(",")
            if float(puntaje) > promedio_general:
                mayores_al_promedio.append((nombre,fecha,puntaje))
                print(f"Nombre: {nombre} puntaje: {puntaje}")
    
mayor = max(estudiantes,key=lambda x:x[2])
menor = min(estudiantes,key=lambda x:x[2])

with open(archivo_salida,"w",encoding="UTF-8") as f_write:
    f_write.write(f"Promedio General: {round(promedio_general,2)}"+ "\n")
    f_write.write(f"Mayores al promedio: \n")    
    for max_prom in mayores_al_promedio:
        nombre,fecha,puntaje = max_prom
        f_write.write(f"Nombre: {nombre} Fecha: {fecha} Puntaje: {puntaje} \n")
    may_nombre,_,may_puntaje = mayor
    min_nombre,_,min_puntaje = menor
    f_write.write("------------------------\n")
    f_write.write(f"Puntaje mas alto: Nombre: {may_nombre} Puntaje: {may_puntaje}\n")
    f_write.write(f"Puntaje mas bajo: Nombre: {min_nombre} Puntaje: {min_puntaje}\n")
    

