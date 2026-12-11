#Areglos Festival
nombres = []
artistas = []
duraciones = []
popularidades = []

def agregar_canciones():
    cantidad = int(input("\nCuántas canciones deseas agregar? "))

    for i in range(cantidad):
        print(f"\n--- Canción {i + 1} ---")

        nombre = input("Nombre de la canción: ")
        artista = input("Artista: ")
        duracion = float(input("Duración en minutos: "))
        popularidad = int(input("Popularidad (1-100): "))

        while popularidad < 1 or popularidad > 100:
            print("La popularidad debe estar entre 1 y 100.")
            popularidad = int(input("Popularidad (1-100): "))

        while duracion <= 0:
            print("La duración debe ser mayor que cero.")
            duracion = float(input("Duración en minutos: "))

        nombres.append(nombre)
        artistas.append(artista)
        duraciones.append(duracion)
        popularidades.append(popularidad)

    print("\nCanciones agregadas correctamente")

def ver_reportes():
    if len(nombres) == 0:
        print("\nNo hay canciones registradas.")
        return

    total_canciones = len(nombres)
    duracion_total = sum(duraciones)
    promedio = sum(popularidades) / total_canciones

    indice_mayor = popularidades.index(max(popularidades))
    indice_menor = popularidades.index(min(popularidades))

    print("\n------REPORTES------")
    print("Número total de canciones:", total_canciones)
    print("Duración total:", round(duracion_total, 2), "minutos")

    print("\nCanción más popular: ")
    print("Nombre: ", nombres[indice_mayor])
    print("Artista: ", artistas[indice_mayor])
    print("Popularidad: ", popularidades[indice_mayor])

    print("\nCanción menos popular: ")
    print("Nombre: ", nombres[indice_menor])
    print("Artista: ", artistas[indice_menor])
    print("Popularidad: ", popularidades[indice_menor])

    print("\nPromedio de popularidad:", round(promedio, 2))

def buscar_canciones():
    if len(nombres) == 0:
        print("\nNo hay canciones registradas.")
        return

    print("\n--------BUSCAR CANCIONES--------")
    print("1. Buscar por artista")
    print("2. Buscar por rango de popularidad")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        artista_buscar = input("Escribe el nombre del artista: ")

        encontrado = False

        for i in range(len(nombres)):
            if artistas[i].lower() == artista_buscar.lower():
                print("\nCanción:", nombres[i])
                print("Artista:", artistas[i])
                print("Duración:", duraciones[i], "minutos")
                print("Popularidad:", popularidades[i])
                encontrado = True
        if not encontrado:
            print("\nNo se encontraron canciones de ese artista.")

    elif opcion == "2":
        minimo = int(input("Popularidad mínima: "))
        maximo = int(input("Popularidad máxima: "))
        if minimo < 1 or maximo > 100 or minimo > maximo:
            print("Rango de popularidad inválido.")
            return

        encontrado = False

        for i in range(len(nombres)):
            if minimo <= popularidades[i] <= maximo:
                print("\nCanción:", nombres[i])
                print("Artista:", artistas[i])
                print("Popularidad:", popularidades[i])
                encontrado = True
        if not encontrado:
            print("\nNo se encontraron canciones en ese rango.")

    else:
        print("\nOpción NO válida.")


def playlist_recomendada():
    if len(nombres) == 0:
        print("\nNo hay canciones registradas.")
        return

    promedio = sum(popularidades) / len(popularidades)

    print("\n-------PLAYLIST RECOMENDADA--------")
    print("Promedio de popularidad: ", round(promedio, 2))
    print("\nCanciones con popularidad superior al promedio:\n")

    encontrado = False

    for i in range(len(nombres)):
        if popularidades[i] > promedio:
            print("Canción: ", nombres[i])
            print("Artista: ", artistas[i])
            print("Popularidad: ", popularidades[i])
            print("-----------------------------")
            encontrado = True

    if not encontrado:
        print("No hay canciones que superen el promedio.")


def menu():
    while True:
        print("\n--------FESTIVAL PLAYLIST--------\n")
        print("1. Agregar canciones")
        print("2. Ver reportes")
        print("3. Buscar canciones")
        print("4. Playlist recomendada")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_canciones()

        elif opcion == "2":
            ver_reportes()

        elif opcion == "3":
            buscar_canciones()

        elif opcion == "4":
            playlist_recomendada()

        elif opcion == "5":
            print("\n Saliendo del Festival Playlist........")
            break

        else:
            print("\nOpción NO válida. Intentalo de Nuevo.")

menu()
