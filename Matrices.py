def crear_sala(filas, columnas):
    return [["L" for _ in range(columnas)] for _ in range(filas)]

def mostrar_sala(sala):
    print("\n------SALA DE CINE------")
    for fila in sala:
        print("  ".join(fila))

def reservar_asiento(sala):
    fila = int(input("Ingresa el número de fila: "))
    columna = int(input("Ingresa el número de columna: "))

    if 1 <= fila <= len(sala) and 1 <= columna <= len(sala[0]):
        if sala[fila - 1][columna - 1] == "L":
            sala[fila - 1][columna - 1] = "X"
            print("Asiento reservado correctamente")
        else:
            print("Este asiento ya está ocupado.")
    else:
        print("Error. El asiento no existe.")

def liberar_asiento(sala):
    fila = int(input("Ingresa el número de fila: "))
    columna = int(input("Ingresa el número de columna: "))

    if 1 <= fila <= len(sala) and 1 <= columna <= len(sala[0]):
        if sala[fila - 1][columna - 1] == "X":
            sala[fila - 1][columna - 1] = "L"
            print("Asiento liberado correctamente")
        else:
            print("Este asiento ya está disponible.")
    else:
        print("Error. El asiento no existe.")

def contar_asientos(sala):
    ocupados = 0
    libres = 0

    for fila in sala:
        for asiento in fila:
            if asiento == "X":
                ocupados += 1
            else:
                libres += 1

    print("\n------ESTADÍSTICAS------")
    print("Asientos libres: ", libres)
    print("Asientos ocupados: ", ocupados)

print("\n---BIENVENIDO A LAS RESERVAS DEL CINE---\n")

filas = int(input("Ingresa el número de filas de la sala del cine: "))
columnas = int(input("Ingresa el número de columnas: "))

while filas <= 0 or columnas <= 0:
    print("Error: Los valores deben ser mayores a cero.")
    filas = int(input("Ingresa el número de filas: "))
    columnas = int(input("Ingresa el número de columnas: "))

sala = crear_sala(filas, columnas)

opcion = 0

while opcion != 5:
    print("\n------MENÚ------")
    print("1. Mostrar sala")
    print("2. Reservar asiento")
    print("3. Liberar asiento")
    print("4. Contar asientos ocupados y libres")
    print("5. Salir")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        mostrar_sala(sala)

    elif opcion == 2:
        reservar_asiento(sala)

    elif opcion == 3:
        liberar_asiento(sala)

    elif opcion == 4:
        contar_asientos(sala)

    elif opcion == 5:
        print("Saliendo de las reservas.......")

    else:
        print("Opción NO válida. Intentalo nuevamente.")
