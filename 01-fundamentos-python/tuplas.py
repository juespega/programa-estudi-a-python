# Tuplas: Colecciones inmutables de elementos
# Las tuplas son similares a las listas, pero no se pueden modificar después de su creación
# Se definen con paréntesis () y los elementos se separan por comas
# Se pueden crear tuplas vacías o con elementos iniciales. Los elementos pueden ser de cualquier tipo de dato, incluyendo otras tuplas. Las tuplas son inmutables, lo que significa que no se pueden modificar después de su creación. Se pueden acceder a los elementos de la tupla mediante índices, que comienzan en 0. También se pueden utilizar índices negativos para acceder a los elementos desde el final de la tupla. Las tuplas son útiles para almacenar colecciones de datos que no deben cambiar y realizar operaciones como acceder a elementos, contar elementos o buscar elementos en la tupla.
# indices: 0  1  2
frutas = ("manzana", "banana", "cereza")
print(frutas)  # Imprime la tupla completa de frutas
print(type(frutas))  # Imprime el tipo de dato de la variable frutas (tuple)
# Acceder a elementos de la tupla mediante índices
print(frutas[0])  # Imprime el primer elemento de la tupla (manzana)
print(frutas[1])  # Imprime el segundo elemento de la tupla (banana)
print(frutas[2])  # Imprime el tercer elemento de la tupla (cereza)
print(len(frutas))  # Imprime la longitud de la tupla frutas (3)
print(frutas[-1])  # Imprime el último elemento de la tupla frutas (cereza)
print(
    frutas[1:3]
)  # Imprime los elementos de la tupla frutas desde el segundo hasta el tercer elemento (banana, cereza)
print(
    frutas[:2]
)  # Imprime los dos primeros elementos de la tupla frutas (manzana, banana)
# Metodos de tuplas: count, index
print(frutas.count("banana"))  # Cuenta cuántas veces aparece el elemento "banana"
print(
    frutas.index("cereza")
)  # Devuelve el índice del primer elemento que coincide con el valor especificado (cereza)

# Tuplas con un solo elemento: Para crear una tupla con un solo elemento, se debe agregar una coma después del elemento.
tupla_un_elemento = ("manzana",)
print(tupla_un_elemento)  # Imprime la tupla con un solo elemento
print(
    type(tupla_un_elemento)
)  # Imprime el tipo de dato de la variable tupla_un_elemento (tuple)

# Tuplas anidadas: Se pueden crear tuplas que contengan otras tuplas como elementos.
tupla_anidada = (1, 2, (3, 4), 5)
print(tupla_anidada)  # Imprime la tupla anidada completa
print(tupla_anidada[2])  # Imprime la tupla anidada en la posición 2 (3, 4)
print(tupla_anidada[2][0])  # Imprime el primer elemento de la tupla anidada

# Desempaquetado de tuplas: Se pueden desempaquetar los elementos de una tupla en variables individuales.
tupla = ("manzana", "banana", "cereza")
print(tupla)  # Imprime la tupla completa
fruta1, fruta2, fruta3 = tupla  # Desempaquetado
print(fruta1)  # Imprime el primer elemento desempaquetado (manzana)
print(fruta2)  # Imprime el segundo elemento desempaquetado (banana)
print(fruta3)  # Imprime el tercer elemento desempaquetado (cereza

# Duplicación de tuplas: Se pueden duplicar los elementos de una tupla utilizando el operador de multiplicación.
tupla = ("manzana", "banana", "cereza")
tupla_duplicada = tupla * 2  # Duplica los elementos de la tupla
print(tupla_duplicada)  # Imprime la tupla duplicada

# Conversión entre listas y tuplas: Se pueden convertir listas en tuplas y viceversa utilizando las funciones tuple() y list().
lista = ["manzana", "banana", "cereza"]
tupla = tuple(lista)  # Convierte la lista en una tupla
print(tupla)  # Imprime la tupla convertida
tupla = ("manzana", "banana", "cereza")
lista = list(tupla)  # Convierte la tupla en una lista
print(lista)  # Imprime la lista convertida

# Recorrer tuplas: Se pueden recorrer los elementos de una tupla utilizando un bucle for.
tupla = ("manzana", "banana", "cereza")
for fruta in tupla:
    print(fruta)  # Imprime cada elemento de la tupla en una línea separada 
