# # Generar un diccionario con un ciclo
# dict = {}
# for i in range(1, 5):
#     dict[i] = i * 2

# print(dict)

# # Ahora hacerlo con dictionary comprehension
# dict_v2 = {i: i * 2 for i in range(1, 5)}
# print(dict_v2)

# Crear dicionarios a partir de listas
import random

countries = ["Col", "Mex", "Bol", "Per"]
poblation = {}

for country in countries:
    poblation[country] = random.randint(1, 1000)

print(poblation)

# Ahora con dictionary comprenhension
poblation_v2 = {country: random.randint(1, 10000) for country in countries}
print(poblation_v2)

# Crear dicionarios a partir de 2 listas
names = ["Nico", "Juli", "Santi"]
ages = ["26", "36", "46"]

print(list(zip(names, ages)))

new_dict = {name: age for (name, age) in zip(names, ages)}
print(new_dict)

# Crear diccionarios con condicional