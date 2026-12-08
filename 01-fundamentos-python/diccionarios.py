# Diccionarios: Los diccionarios son estructuras de datos que almacenan pares clave-valor. Cada clave es única y se utiliza para acceder a su valor correspondiente.
# Se pueden crear diccionarios vacíos o con elementos iniciales. Los elementos pueden ser de cualquier tipo de dato, incluyendo otros diccionarios. Los diccionarios son mutables, lo que significa que se pueden modificar después de su creación. Se pueden acceder a los valores del diccionario mediante sus claves. También se pueden utilizar métodos para agregar, eliminar o modificar elementos en el diccionario. Los diccionarios son útiles para almacenar datos relacionados y realizar operaciones de búsqueda y actualización de valores.
# Crear un diccionario vacío
diccionario_vacio = {}
print(type(diccionario_vacio))  # Imprime el tipo de dato del diccionario vacío (dict)
print(diccionario_vacio)  # Imprime el diccionario vacío
# Crear un diccionario con elementos iniciales
diccionario = {"nombre": "Juan", "edad": 30, "ciudad": "Madrid"}
print(diccionario)  # Imprime el diccionario completo
# Acceder a los valores del diccionario mediante sus claves
print(diccionario["nombre"])  # Imprime el valor asociado a la clave "nombre"
print(diccionario.get("edad"))  # Imprime el valor asociado a la clave "edad"
# la diferencia entre diccionario["clave"] y diccionario.get("clave") es que el primero genera un error si la clave no existe, mientras que el segundo devuelve None.
# Agregar elementos a un diccionario
diccionario["profesion"] = "Ingeniero"  # Agrega un nuevo par clave-valor al diccionario
print(diccionario)  # Imprime el diccionario después de agregar el nuevo elemento
# Modificar elementos de un diccionario
diccionario["edad"] = 31  # Modifica el valor asociado a la clave "edad"
print(diccionario)  # Imprime el diccionario después de modificar el elemento
# Eliminar elementos de un diccionario
del diccionario["ciudad"]  # Elimina el par clave-valor asociado a la clave "ciudad"
print(diccionario)  # Imprime el diccionario después de eliminar el elemento
# Métodos de diccionarios: keys, values, items, pop, popitem
print(diccionario.keys())  # Imprime las claves del diccionario
print(diccionario.values())  # Imprime los valores del diccionario
print(diccionario.items())  # Imprime los pares clave-valor del diccionario
valor_eliminado = diccionario.pop(
    "profesion"
)  # Elimina el par clave-valor asociado a la clave "profesion" y devuelve su valor
print(valor_eliminado)  # Imprime el valor eliminado
print(diccionario)  # Imprime el diccionario después de eliminar el elemento
clave_valor_eliminado = (
    diccionario.popitem()
)  # Elimina el último par clave-valor agregado al diccionario y devuelve una tupla con la clave y el valor eliminados
print(clave_valor_eliminado)  # Imprime la tupla con la clave y el valor eliminados
print(diccionario)  # Imprime el diccionario después de eliminar el último elemento
# Recorrer un diccionario: Se pueden recorrer los elementos de un diccionario utilizando un bucle for.
for clave in diccionario:
    print(
        clave, diccionario[clave]
    )  # Imprime cada clave y su valor asociado en el diccionario

# update: Se pueden actualizar los valores de un diccionario utilizando el método update().
diccionario.update({"edad": 32, "profesion": "Arquitecto"})
print(diccionario)  # Imprime el diccionario después de actualizar los valores


# anidar diccionarios: Se pueden crear diccionarios que contengan otros diccionarios como valores.
diccionario_anidado = {
    "persona1": {"nombre": "Juan", "edad": 30},
    "persona2": {"nombre": "Ana", "edad": 25},
}
print(diccionario_anidado)  # Imprime el diccionario anidado completo
print(
    diccionario_anidado["persona1"]["nombre"]
)  # Imprime el valor asociado a la clave "nombre" del diccionario anidado "persona1"
