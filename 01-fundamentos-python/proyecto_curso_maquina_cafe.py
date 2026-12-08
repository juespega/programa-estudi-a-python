# Una maquina de café que registra los pedidos de cada cliente.
# Lo iremos desarrollando paso a paso, con los temas que se van visualizando.
# Etapa 1 de 6, El archivo .py con tus variables y manipulación de texto.
# Aquí tienes el punto de partida para tu máquina de café, listo para estructurar las variables y los pedidos de tus clientes.
# - Definir las variables base de tu cafetera usando nombres válidos y coherentes.
# - Combinar distintos tipos de datos (texto, números, booleanos) para representar los pedidos.
# - Aplicar manipulación de strings con métodos como upper, lower o strip.
# - Incluir comentarios que documenten la estructura de los datos iniciales.

print("====Bienvenido a la máquina de café====\n")
# Solicitar el nombre del cliente y manipular el texto para que tenga la primera letra en mayúscula
cliente = input("Por favor, ingresa tu nombre: ")
cliente = (
    cliente.strip().title()
)  # Eliminar espacios y poner la primera letra en mayúscula
print(f"Hola {cliente}, gracias por tu visita.")

# Menu de café con precios y opciones para el cliente
print("\n====Menú de café====")
print("1. Espresso >> $2.00")
print("2. Latte >> $2.50")
print("3. Cappuccino >> $3.00")
print("4. Americano >> $2.50")

# Lista de bebidas y precios correspondientes
lista_bebidas = ["Espresso", "Latte", "Cappuccino", "Americano"]
precios = [2.00, 2.50, 3.00, 2.50]

# Solicitar al cliente que seleccione una bebida y validar la entrada
bebida = input("\nPor favor, selecciona tu bebida (1-4): ")
print(f"Has seleccionado {lista_bebidas[int(bebida) - 1]}.")

# Solicitar al cliente la cantidad de tazas que desea y convertir la entrada a un número entero
cantidad = input("\n¿Cuántas tazas deseas? ")
cantidad = int(cantidad)  # Convertir la cantidad a un número entero
print(f"Has pedido {cantidad} taza(s) de {lista_bebidas[int(bebida) - 1]}.")

# Calcular el precio total del pedido y mostrarlo al cliente
precio_total = precios[int(bebida) - 1] * cantidad
print(f"\nEl precio total es: ${precio_total:.2f}")

pedido_pagado = True  # Variable booleana para indicar si el pedido ha sido pagado
