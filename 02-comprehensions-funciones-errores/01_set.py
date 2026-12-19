set_countries = {"Col", "Mex", "Bol"}
print(set_countries)
print(type(set_countries))

set_numbers = {1, 2, 2, 443, 23}
print(set_numbers)

set_types = {1, "Hola", False, 12.12}
print(set_types)

# Convertir un String en un conjunto
set_from_string = set("Hola")
print(set_from_string)

# Convertir una Tupla en un conjunto
set_from_tuples = set(("abc", "def", "ghi", "abc"))
print(set_from_tuples)

# Convertir una lista en un conjunto
numbers = [1, 2, 3, 1, 2, 3, 4]
set_numbers = set(numbers)
print(set_numbers)

# Convertir un conjunto en una lista
unique_numbers = list(set_numbers)
print(unique_numbers)
