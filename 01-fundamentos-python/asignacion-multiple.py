# Asignar múltiples valores a múltiples variables
x, y, z = "Manzana", "Pera", "Naranja"
print(x, y, z)

# Asignar el mismo valor a múltiples variables
x = y = z = "Fruta"
print(x, y, z)

# concatenar variables con la "," deja un espacio entre ellas
# concatena variables con el "+" no deja espacio entre ellas

print(x + y + z)  # Concatenación sin espacio

# Ojo la concatenación es para variables de tipo string, si son de otro tipo se debe convertir a string con str()
