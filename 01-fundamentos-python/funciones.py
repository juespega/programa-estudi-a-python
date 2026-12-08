# Funciones: las funciones son bloques de código reutilizables que realizan una tarea específica. Se definen utilizando la palabra clave def, seguida del nombre de la función y paréntesis que pueden contener parámetros. Las funciones pueden devolver valores utilizando la palabra clave return.
# Definir una función sin parámetros
def saludar():
    print("¡Hola!")


# Definir una función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")


# Funciones con argumentos que tiene valor por decto:
def saludar_2(nombre, nacionalidad="Colombiana"):
    print(f"Hola {nombre}, tu nacionalidad es: {nacionalidad}")


# Definir una función con múltiples parámetros
def sumar(a, b):  # Se llaman argumentos al momento de definir la función.
    return a + b


def funcion():
    pass


# Llamar a la función
saludar()  # Imprime "¡Hola!"

# Llamar a la función
saludar_persona("Alice")  # Imprime "¡Hola, Alice!"

# Llamar la función
print(sumar(10, 20))  # Se llaman parametros al momento de llamar la función.

saludar_2("Julián")
saludar_2("Esteban", "Brasilera")
