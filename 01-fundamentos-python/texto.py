# Imprimir texto con "comillas"
print("Hola 'Mundo'")  # Comillas simples dentro de comillas dobles
print('Hola "Mundo"')  # Comillas dobles dentro de comillas simples

ingles = "I'm learning Python"
print(ingles)  # Comillas simples dentro de comillas dobles

multiline = """Este es un texto
que ocupa varias líneas"""
print(multiline)  # Imprimir texto en varias líneas

# Contar la cantidad de caracteres en un string
texto = "Hola Mundo"
print(len(texto))  # Imprime la cantidad de caracteres en el string

# Validar si un string contiene un substring
texto = "Hola Mundo"
print("Mundo" in texto)  # True

validacion = "Python" in texto  # False
print(validacion)

# Validar si un string no contiene un substring
texto = "Hola Mundo"
print("Python" not in texto)  # True

# Convertir un string a mayúsculas
texto = "Hola Mundo"
print(texto.upper())  # Imprime "HOLA MUNDO"

# Convertir un string a minúsculas
texto = "Hola Mundo"
texto_minusculas = texto.lower()
print(texto_minusculas)  # Imprime "hola mundo"

# Convertir un string a título (primera letra de cada palabra en mayúscula)
texto = "hola mundo"
print(texto.title())  # Imprime "Hola Mundo"

# indicar la posición de un substring dentro de un string
texto = "Hola Mundo"
print(texto.find("Mundo"))  # Imprime 5, que es la posición

# Extraer un substring de un string
texto = "Hola Mundo"
substring = texto[0:4]  # Extrae los caracteres desde la posición 0
print(substring)  # Imprime "Hola"

# Reemplazar un substring dentro de un string
texto = "Hola Mundo"
nuevo_texto = texto.replace("Mundo", "Python")
print(nuevo_texto)  # Imprime "Hola Python"

# Convetir un string a una lista de caracteres
texto = "Hola Mundo"
lista_caracteres = list(texto)
print(lista_caracteres)  # Imprime ['H', 'o', 'l', 'a', ' ', 'M', 'u', 'n', 'd', 'o']

# Texto dividido en palabras
texto = "Hola Mundo"
palabras = texto.split(
    " "
)  # Divide el texto en palabras usando el espacio como separador
print(palabras)  # Imprime ['Hola', 'Mundo']
