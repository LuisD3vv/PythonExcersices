# Proyecto: Sistema Bancario CLI (Python Puro)

## Objetivo

Construir un sistema bancario por consola que crezca por versiones
mientras aprendes conceptos nuevos de Python. El objetivo no es terminar
rápido, sino mejorar el proyecto poco a poco.

------------------------------------------------------------------------

# Versión 0.1 -- Base del sistema

## Clases

-   `Cliente`
-   `Cuenta`
-   `Banco`

## Funcionalidades

-   Crear cliente.
-   Crear cuenta.
-   Depositar dinero.
-   Retirar dinero.
-   Consultar saldo.

### Conceptos

-   Clases
-   Objetos
-   Encapsulación
-   Métodos

------------------------------------------------------------------------

# Versión 0.2 -- Transferencias

## Funcionalidades

-   Transferir dinero entre cuentas.

### Validaciones

-   La cuenta existe.
-   El saldo es suficiente.
-   No permitir transferencias a la misma cuenta.

### Conceptos

-   Búsquedas
-   Validaciones
-   Relaciones entre objetos

------------------------------------------------------------------------

# Versión 0.3 -- Historial de movimientos

Registrar cada operación:

-   Depósito
-   Retiro
-   Transferencia

Cada movimiento debe guardar:

-   Fecha
-   Tipo
-   Cantidad
-   Cuenta origen
-   Cuenta destino (si aplica)

### Conceptos

-   `datetime`
-   Listas de objetos

------------------------------------------------------------------------

# Versión 0.4 -- Persistencia

Guardar y cargar la información.

Orden sugerido:

1.  JSON
2.  CSV
3.  SQLite (opcional)

### Conceptos

-   Archivos
-   Serialización

------------------------------------------------------------------------

# Versión 0.5 -- Menú interactivo

Crear un menú en consola.

Ejemplo:

1.  Crear cliente
2.  Crear cuenta
3.  Depositar
4.  Retirar
5.  Transferir
6.  Historial
7.  Salir

### Conceptos

-   Bucles
-   Funciones
-   Organización del programa

------------------------------------------------------------------------

# Versión 0.6 -- Modularización

Organiza el proyecto así:

``` text
banco/

├── main.py
├── banco.py
├── cliente.py
├── cuenta.py
├── menu.py
├── persistencia.py
├── excepciones.py
└── utilidades.py
```

### Conceptos

-   Módulos
-   Imports
-   Organización de proyectos

------------------------------------------------------------------------

# Versión 0.7 -- Excepciones personalizadas

Crear excepciones como:

-   SaldoInsuficiente
-   CuentaNoExiste
-   ClienteDuplicado

### Conceptos

-   Herencia
-   Excepciones

------------------------------------------------------------------------

# Versión 0.8 -- Decoradores

Crear un decorador para registrar automáticamente las operaciones
realizadas.

### Conceptos

-   Decoradores
-   Funciones de orden superior

------------------------------------------------------------------------

# Versión 0.9 -- Generadores

Crear un generador para recorrer el historial de movimientos.

### Conceptos

-   `yield`
-   Iteradores

------------------------------------------------------------------------

# Versión 1.0 -- Context Managers

Implementar un Context Manager propio.

Ejemplo:

``` python
with Banco() as banco:
    ...
```

### Conceptos

-   `__enter__`
-   `__exit__`

------------------------------------------------------------------------

# Versión 1.1 -- Dataclasses

Refactorizar las clases usando `@dataclass` donde tenga sentido.

------------------------------------------------------------------------

# Versión 1.2 -- Type Hints

Agregar anotaciones de tipos a todo el proyecto.

------------------------------------------------------------------------

# Versión 1.3 -- Enums

Usar `Enum` para representar los tipos de movimiento.

------------------------------------------------------------------------

# Versión 1.4 -- Logging

Sustituir los `print()` de depuración por el módulo `logging`.

------------------------------------------------------------------------

# Versión 1.5 -- Pruebas

Agregar pruebas unitarias.

Opciones:

-   unittest
-   pytest

------------------------------------------------------------------------

# Reglas del proyecto

-   Priorizar que **funcione** antes de embellecer el código.
-   Refactorizar después de completar cada versión.
-   Agregar una sola característica nueva por versión.
-   Intentar resolver cada problema antes de buscar ayuda.
-   Documentar las decisiones importantes.

------------------------------------------------------------------------

# Filosofía

> Versión 0.1: Funciona.

> Versión 0.5: Está organizada.

> Versión 1.0: Es sólida.

> Versión 2.0: Se puede enseñar con orgullo.
