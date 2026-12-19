# Lista de números del 1 al 10
# numbers = []
# for element in range(1, 11):
#     numbers.append(element)

# print(numbers)

# Ahora con list comprenhension
# numbers_v2 = [element for element in range(1, 11)]
# print(numbers_v2)

# Lista de números del 1 al 10 multiplicando cada elemento * 2
# for element in range(1, 11):
#     numbers.append(element * 2)

# print(numbers)

# # Ahora con list comprenhension multiplicando cada elemento * 2
# numbers_v2 = [element * 2 for element in range(1, 11)]
# print(numbers_v2)

# Lists de números pares
numbers = []
for element in range(1, 11):
    if element % 2 == 0:
        numbers.append(element * 2)

print(numbers)

# Ahora en lists comprehension
numbers_v2 = [element * 2 for element in range(1, 11) if element % 2 == 0]
print(numbers_v2)
