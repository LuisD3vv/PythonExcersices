# Las cadenas en python son inmutables

# no podemos hacer

```python
    string = "Luis"
    string[1] = "A"
    -> TypeError
```
para trabajar con la cadena y modificarla, podemos transformarla en una lista y usar directamenmte indice sobre ella, posteriormente usar "".join() para unir nuevamenta los elementos de la lista en una 

## El metodo replace no cambia la variable original
se crea una nueva cadena con el cambio pero no modifica la original, a demas no tiene sentido usar .remplace por un solo carac ter porque ya sabemos la posicion (en el caso de usar enumerate y convertir el string en una lista)