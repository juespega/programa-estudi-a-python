set_a = {"Col", "Mex", "Bol"}
set_b = {"Per", "Bol"}

# Unión de Conjuntos
set_c = set_a.union(set_b)  # Método union
print(set_c)

print(set_a | set_b)  # Este operador lógico "|"" también hace la operación de la unión

# Intersección de Conjuntos
set_d = set_a.intersection(set_b)
print(set_d)

print(set_a & set_b)

# Diferencia de Conjuntos
set_e = set_a.difference(set_b)
print(set_e)

print(set_a - set_b)

# Diferencia simetríca
set_f = set_a.symmetric_difference(set_b)
print(set_f)

print(set_a ^ set_b)
