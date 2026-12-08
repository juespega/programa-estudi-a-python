# LISTAS: Las listas son ordenadas, modificables y permiten valores duplicados. Se definen con corchetes [] y los elementos se separan por comas.
# Se pueden crear listas vacías o con elementos iniciales. Los elementos pueden ser de cualquier tipo de dato, incluyendo otras listas. Las listas son mutables, lo que significa que se pueden modificar después de su creación. Se pueden acceder a los elementos de la lista mediante índices, que comienzan en 0. También se pueden utilizar índices negativos para acceder a los elementos desde el final de la lista. Las listas son útiles para almacenar colecciones de datos y realizar operaciones como agregar, eliminar o modificar elementos, así como para iterar sobre los elementos de la lista.

# indices: 0  1  2
frutas = ["manzana", "banana", "cereza"]
print(frutas)  # Imprime la lista completa de frutas
print(type(frutas))  # Imprime el tipo de dato de la variable frutas (list)
# Acceder a elementos de la lista mediante índices
print(frutas[0])  # Imprime el primer elemento de la lista (manzana)
print(frutas[1])  # Imprime el segundo elemento de la lista (banana)

frutas[1] = "naranja"  # Modifica el segundo elemento de la lista (banana -> naranja)
print(frutas)  # Imprime la lista completa de frutas después de la modificación

lista = ["Julian", 5, True, 3.14]  # Lista con elementos de diferentes tipos de datos
print(lista)  # Imprime la lista completa
print(type(lista))  # Imprime el tipo de dato de la variable lista (list)

print(len(frutas))  # Imprime la longitud de la lista frutas (3)
print(len(lista))  # Imprime la longitud de la lista lista (4)

print(frutas[-1])  # Imprime el último elemento de la lista frutas (cereza)
print(
    frutas[1:3]
)  # Imprime los elementos de la lista frutas desde el segundo hasta el tercer elemento (banana, cereza)
print(
    frutas[:2]
)  # Imprime los dos primeros elementos de la lista frutas (manzana, banana)
if "cereza" in frutas:
    print(
        "La cereza está en la lista de frutas"
    )  # Imprime si la cereza está en la lista de frutas

# Metodos de listas: append, insert, remove, pop, clear, index, count, sort, reverse, copy
frutas.append("kiwi")  # Agrega un elemento al final de la lista frutas
print(frutas)  # Imprime la lista completa de frutas después de agregar el kiwi
frutas.insert(1, "pera")  # Inserta un elemento en la posición 1 de la lista frutas
print(frutas)  # Imprime la lista completa de frutas después de insertar la pera
frutas.remove(
    "cereza"
)  # Elimina el primer elemento que coincide con el valor especificado (cereza) de la lista frutas
print(frutas)  # Imprime la lista completa de frutas después de eliminar la cereza
frutas.pop()  # Elimina el último elemento de la lista frutas
print(frutas)  # Imprime la lista completa de frutas después de eliminar
frutas.clear()  # Elimina todos los elementos de la lista frutas
print(
    frutas
)  # Imprime la lista completa de frutas después de eliminar todos los elementos
frutas = ["manzana", "banana", "cereza"]
frutas.sort()  # Ordena los elementos de la lista frutas en orden alfabético
print(frutas)  # Imprime la lista completa de frutas después de ordenar
frutas.reverse()  # Invierte el orden de los elementos de la lista frutas
print(frutas)  # Imprime la lista completa de frutas después de invertir el orden
frutas2 = frutas.copy()  # Crea una copia de la lista frutas
print(frutas2)  # Imprime la lista completa de frutas2 (copia de frutas)
print(
    frutas.count("banana")
)  # Cuenta cuántas veces aparece el elemento "banana" en la lista frutas
