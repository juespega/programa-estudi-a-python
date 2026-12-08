# Conjuntos: los conjuntos son colecciones desordenadas de elementos únicos. Se pueden crear utilizando llaves {} o la función set().
# Los conjuntos no permiten elementos duplicados y no tienen un orden específico. Se pueden realizar operaciones como unión, intersección, diferencia y diferencia simétrica entre conjuntos. Los conjuntos son útiles para almacenar elementos únicos y realizar operaciones de conjunto.
# Crear un conjunto vacío
conjunto_vacio = set()
print(type(conjunto_vacio))  # Imprime el tipo de dato del conjunto vacío (set)
print(conjunto_vacio)  # Imprime el conjunto vacío
# Crear un conjunto con elementos iniciales
conjunto = {1, 2, 3, 4, 5}
print(conjunto)  # Imprime el conjunto completo
# Agregar elementos a un conjunto
conjunto.add(6)  # Agrega un elemento al conjunto
print(conjunto)  # Imprime el conjunto después de agregar el elemento
# Intentar agregar un elemento duplicado a un conjunto
conjunto.add(3)  # No se agregará el elemento duplicado
print(conjunto)  # Imprime el conjunto después de intentar agregar el elemento duplicado
# Eliminar elementos de un conjunto
conjunto.remove(2)  # Elimina un elemento del conjunto
print(conjunto)  # Imprime el conjunto después de eliminar el elemento
# Intentar eliminar un elemento que no existe en el conjunto
# conjunto.remove(10)  # Esto generará un error si el elemento no existe en el conjunto
conjunto.discard(10)  # No generará un error si el elemento no existe en el conjunto
print(
    conjunto
)  # Imprime el conjunto después de intentar eliminar un elemento que no existe
# Operaciones de conjuntos: unión, intersección, diferencia y diferencia simétrica
conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}
# Unión de conjuntos
union = conjunto_a.union(conjunto_b)
print(union)  # Imprime la unión de los conjuntos (1, 2, 3, 4, 5, 6)
# Intersección de conjuntos
interseccion = conjunto_a.intersection(conjunto_b)
print(interseccion)  # Imprime la intersección de los conjuntos (3, 4)
# Diferencia de conjuntos
diferencia = conjunto_a.difference(conjunto_b)
print(diferencia)  # Imprime la diferencia de los conjuntos (1, 2)
# Diferencia simétrica de conjuntos
diferencia_simetrica = conjunto_a.symmetric_difference(conjunto_b)
print(
    diferencia_simetrica
)  # Imprime la diferencia simétrica de los conjuntos (1, 2, 5, 6)
# Verificar si un conjunto es subconjunto de otro
print(conjunto_a.issubset(union))  # Imprime True
# Verificar si un conjunto es superconjunto de otro
print(union.issuperset(conjunto_a))  # Imprime True
# Verificar si dos conjuntos son disjuntos (no tienen elementos en común)
print(conjunto_a.isdisjoint(conjunto_b))  # Imprime False
# Verificar si un conjunto es igual a otro
conjunto_c = {1, 2, 3, 4}
print(conjunto_a == conjunto_c)  # Imprime True
# Recorrer un conjunto: Se pueden recorrer los elementos de un conjunto utilizando un bucle for.
for elemento in conjunto_a:
    print(elemento)  # Imprime cada elemento del conjunto_a

# Buscar un elemento en un conjunto: Se puede verificar si un elemento está presente en un conjunto utilizando el operador in.
if 3 in conjunto_a:
    print(
        "El elemento 3 está en el conjunto_a"
    )  # Imprime si el elemento 3 está en el conjunto_a
