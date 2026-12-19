set_countries = {"Col", "Mex", "Bol"}

# Tamaño del conjunto
size = len(set_countries)
print(size)

# Validar si un elemento está dentro de un conjunto
print("Col" in set_countries)
print("Per" in set_countries)

# Agregar elementos a un conjunto ADD
set_countries.add("Per")
print(set_countries)
set_countries.add("Per")  # No agrega elementos duplicados
print(set_countries)

# Actualizar un conjunto con un subconjunto UPDATE
set_countries.update({"Arg", "Ecu", "Per"})
print(set_countries)

# Eliminar elementos de un conjunto REMOVE
set_countries.remove("Col")
print(set_countries)

# Cuando se intenga remover un elemento que no está en el conjunto .remove genera error.

set_countries.discard("ar")
print(set_countries)

# Con .discard no genera error si se intenta eliminar un elemento que no hace parte del conjunto.

# Limpiar el conjunto (eliminar todos sus elementos)
set_countries.clear()
print(set_countries)
