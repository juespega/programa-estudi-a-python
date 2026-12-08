palabra = "Python"

for letra in palabra:
    print(letra)  # Imprime cada letra de la palabra "Python" en una línea separada

frutas = ["manzana", "banana", "cereza"]
adjetivos = ["roja", "madura", "dulce"]

for fruta in frutas:
    if fruta == "banana":
        break  # Sale del bucle si encuentra "banana"
    print(fruta)  # Imprime cada fruta de la lista "frutas" hasta encontrar "banana"

for fruta in frutas:
    if fruta == "banana":
        continue  # Salta la iteración si encuentra "banana"
    print(fruta)  # Imprime cada fruta de la lista "frutas" excepto "banana"
else:
    print(
        "No se encontraron más frutas"
    )  # Se ejecuta si el bucle termina sin interrupciones

for i in range(5):
    print(i)  # Imprime los números del 0 al 4 en una línea separada

for i in range(3, 5):
    print(i)  # Imprime los números del 3 al 4 en una línea separada

for i in range(0, 10, 2):
    print(i)  # Imprime los números del 0 al 10 de 2 en 2 en una línea separada

for adjetivo in adjetivos:
    for fruta in frutas:
        print(
            f"{adjetivo} {fruta}"
        )  # Imprime cada combinación de adjetivo y fruta en una línea separada
