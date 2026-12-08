# Función Lambda: Una función lambda es una función anónima y de una sola expresión en Python. Se usa cuando necesitas una función pequeña sin darle nombre.

# Sintaxis lambda argumentos : expresión

x = lambda a: a + 10

print(x(5))

x = lambda a, b: a + b
print(x(2, 3))


def mifuncion(n):
    return lambda a: a * n


duplicador = mifuncion(2)
triplicador = mifuncion(3)

print(duplicador(5))
print(triplicador(10))
