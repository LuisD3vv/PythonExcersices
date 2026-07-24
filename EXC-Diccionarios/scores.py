if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split() #El * se llama extended iterable unpacking (desempaquetado extendido).
        # "quédate con todo lo que sobre para que el desempaquetado funcione".
        '''
        es algo asi

        input = luis 1 2 2
        input.split() = ['luis','1','2','2']

        name = 'luis'
        y todo lo que sobra va para line, que en este caso es un objeto map que convertimos en lista

        line = ['1','2','2'] y map convierte cada numero a float, porque el split funciona solo con cadenas.
        '''
        scores = list(map(float, line))
        student_marks[name] = scores # una lista de calificaciones

    query_name = input()
    scores = student_marks[query_name] # obtienes una lista de calificaciones previamente mapeada
    avg = sum(scores) / len(scores)
    print(f"{avg:.2f}") # formateo de salida de decimales despues del punto, a dos y de punto flotante