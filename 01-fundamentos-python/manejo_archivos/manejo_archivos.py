# open es una función integrada de python que nos permite manipular archivos, hay que pasarle fos argumentos, el nombre del archivo y el modo con el que queremos manipularlo:
# R (read) lectura
# W (write) escritura
# X (crea archivo nuevo)

# f = open("archivo.txt", "r")
# print(f.readline())
# f.close # Ejecutar estas líneas generan un error "FileNotFoundError"

# try:
#     f = open("archivo.txt", "r")
#     print(f.readline())
#     f.close
# except FileNotFoundError:
#     print("No se ha encontrado el archivo")


# try:
#     with open(
#         "archivo.txt", "r", encoding="utf-8"
#     ) as f:  # El with permite abrir y cerrar el archivo de forma automática.
#         print(f.readline())  # Lee una línes
#         print(f.readline())  # Lee la siguiente línea
# except FileNotFoundError:
#     print("No se ha encontrado el archivo")


# try:
#     with open(
#         "archivo.txt", "w"
#     ) as f:  # La w va a sobre escribir lo que haya en el archivo
#         f.write("Hola mundo desde write en el with")
#     with open("archivo.txt", "r", encoding="utf-8") as f:
#         print(f.readline())
# except FileNotFoundError:
#     print("No se ha encontrado el archivo")

# try:
#     with open(
#         "archivo.txt", "a"
#     ) as f:  # La a va a escribir, pero a continuación de lo que ya está.
#         f.write("\n")  # Salto de línea
#         f.write(" Hola mundo desde write en el with")
#     with open("archivo.txt", "r", encoding="utf-8") as f:
#         print(f.read())  # read: lee todo el archivo
# except FileNotFoundError:
#     print("No se ha encontrado el archivo")


try:
    with open(
        "archivo.txt", "r", encoding="utf-8"
    ) as f:  # El with permite abrir y cerrar el archivo de forma automática.
        print(f.readline())  # Lee una línes
        print(f.readline())  # Lee la siguiente línea
except FileNotFoundError:
    open("archivo.txt", "x")
    print("No se ha encontrado el archivo")

try:
    with open(
        "archivo.txt", "a"
    ) as f:  # La a va a escribir, pero a continuación de lo que ya está.
        f.write("\n")  # Salto de línea
        f.write(" Hola mundo desde write en el with")
    with open("archivo.txt", "r", encoding="utf-8") as f:
        print(f.read())  # read: lee todo el archivo
except FileNotFoundError:
    print("No se ha encontrado el archivo")
