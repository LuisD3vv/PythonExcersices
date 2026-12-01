# Version preliminar
def analizar_calificaciones(estudiantes):
    # valores prefijos, como conocemos la lista podemos hacer esto
    p_es = ""
    m_es = ""
    
    aprobados = []
    promedios = dict.fromkeys(estudiantes,0)  # crear claves con un iterable predefinido

    # guardamos las sumas
    for estudiante,lista_cal in estudiantes.items():
        for calif in lista_cal:
            promedios[estudiante]+= calif
    
    # Actualizamos el diccionario con los promedios
    for estudiante,suma in promedios.items():
        prom_temp = promedios[estudiante] = suma / 3 
        promedios[estudiante] = suma / 3 #  no deberia de ser asi, porque le quita dinamismo
        if prom_temp >= 70:
            aprobados.append(estudiante)

    # buscamos el peor y el mejor
    mayor_actual = promedios["Luis"]
    menor_actual = promedios["Luis"]
    for estudiante,promedio in promedios.items():
        # aqui ya tenemos al promedio mamon
        # bastante rudimentario
        if promedio > mayor_actual:
            mayor_actual = promedio
            m_es = estudiante
        
        elif promedio < menor_actual:
            menor_actual = promedio
            p_es = estudiante
    
    return {"promedios":promedios,"mejor":m_es ,"peor":p_es,"aprobados":aprobados}

estudiantes = {
    "Luis": [90, 85, 100],
    "Ana": [70, 95, 80],
    "Pedro": [60, 55, 70],
    "Martha": [100, 100, 95]
}

if __name__ == "__main__":
    resultado = analizar_calificaciones(estudiantes)
    if resultado is not None:
        print(resultado)