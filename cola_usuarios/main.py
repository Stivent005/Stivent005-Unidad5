from collections import deque
from datetime import datetime

# Lista de usuarios
lista_usuarios = []

# Colas
cola_cedula = deque()
cola_fecha = deque()
cola_genero = deque()

# Cola prioritaria
cola_prioritaria = deque()


def calcular_edad(fecha_nacimiento):
    hoy = datetime.now()
    nacimiento = datetime.strptime(fecha_nacimiento, "%Y-%m-%d")
    edad = hoy.year - nacimiento.year
    return edad


def registrar_usuario():
    nombre = input("Nombre: ")
    cedula = input("Cédula: ")
    fecha_nacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ")
    genero = input("Género (M/F): ")

    usuario = {
        "nombre": nombre,
        "cedula": cedula,
        "fecha": fecha_nacimiento,
        "genero": genero
    }

    lista_usuarios.append(usuario)

    cola_cedula.append(cedula)
    cola_fecha.append(fecha_nacimiento)
    cola_genero.append(genero)

    edad = calcular_edad(fecha_nacimiento)

    if genero.upper() == "F" or edad >= 60:
        cola_prioritaria.append(usuario)

    print("Usuario registrado correctamente\n")


def mostrar_datos():
    print("\nLista de usuarios:")
    for u in lista_usuarios:
        print(u)

    print("\nCola de cédulas:")
    print(list(cola_cedula))

    print("\nCola de fechas:")
    print(list(cola_fecha))

    print("\nCola de géneros:")
    print(list(cola_genero))

    print("\nCola prioritaria:")
    for p in cola_prioritaria:
        print(p)


def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar usuario")
        print("2. Mostrar datos")
        print("3. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            mostrar_datos()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")


menu()