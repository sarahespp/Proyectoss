# CineMatch Avance 9
# Manejo de archivos

# Ruta del archivo que contiene las películas.
RUTA_ARCHIVO = "./peliculas.txt"

# Lee el archivo y construye la matriz de películas.
def cargar_peliculas():
    archivo = open(RUTA_ARCHIVO, "r")
    contenido = archivo.read()
    archivo.close()

    peliculas = []
    lineas = contenido.split("\n")

    # Separa los datos de cada película y los agrega a la matriz.
    for linea in lineas:
        if linea.strip() != "":
            datos = linea.strip().split(",")
            nombre = datos[0]
            genero = datos[1]
            duracion = int(datos[2])
            calificacion = float(datos[3])

            peliculas.append([nombre, genero, duracion, calificacion])

    return peliculas

peliculas = cargar_peliculas()

# Guarda la matriz actualizada en el archivo de películas.
def guardar_peliculas(peliculas):
    archivo = open(RUTA_ARCHIVO, "w")

    # Recorre la matriz y escribe cada película en una línea.
    for pelicula in peliculas:
        linea = pelicula[0] + "," + pelicula[1] + "," + str(pelicula[2]) + "," + str(pelicula[3])
        archivo.write(linea + "\n")

    archivo.close()

# Permite agregar una película nueva a la biblioteca.
def agregar_pelicula(peliculas):
    print("\nAgregar una nueva película")

    nombre = input("Nombre de la película: ").strip().capitalize()
    genero = pedir_genero()

    duracion = input("Duración en minutos: ").strip()

    while not duracion.isdigit() or int(duracion) <= 0:
        print("Ingresa una duración válida.")
        duracion = input("Duración en minutos: ").strip()

    calificacion = input("Calificación (0 a 10): ").strip()

    while not calificacion.replace(".", "", 1).isdigit() or float(calificacion) > 10:
        print("Ingresa una calificación válida.")
        calificacion = input("Calificación (0 a 10): ").strip()

    # Agrega los datos a la matriz.
    peliculas.append([nombre, genero, int(duracion), float(calificacion)])

    # Guarda la matriz actualizada en el archivo.
    guardar_peliculas(peliculas)

    print("\n¡Película agregada correctamente!")

# Permite eliminar una película de la biblioteca.
def eliminar_pelicula(peliculas):
    print("\nEliminar una película")

    # Muestra las películas disponibles.
    for i in range(len(peliculas)):
        print(i + 1, peliculas[i][0])

    numero = input("\nEscribe el número de la película que deseas eliminar: ").strip()

    # Valida que el número seleccionado exista.
    while not numero.isdigit() or int(numero) < 1 or int(numero) > len(peliculas):
        print("Opción no válida. Intenta nuevamente.")
        numero = input("Escribe el número de la película que deseas eliminar: ").strip()

    numero = int(numero)

    # Elimina la película seleccionada de la matriz.
    pelicula_eliminada = peliculas.pop(numero - 1)

    # Actualiza el archivo con la matriz modificada.
    guardar_peliculas(peliculas)

    print("\nLa película", pelicula_eliminada[0], "fue eliminada correctamente.")

# Muestra las opciones para administrar las películas.
def administrar_peliculas(peliculas):
    opcion = ""

    while opcion != "3":
        print("\n===== ADMINISTRAR PELÍCULAS =====")
        print("1. Agregar película")
        print("2. Eliminar película")
        print("3. Regresar")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            agregar_pelicula(peliculas)

        elif opcion == "2":
            eliminar_pelicula(peliculas)

        elif opcion == "3":
            print("\nRegresando al menú principal...")

        else:
            print("Opción no válida. Intenta nuevamente.")

# Muestra el mensaje de bienvenida al usuario.
def mostrar_bienvenida():
    print("Bienvenido a CineMatch")
    print("Encuentra una película de acuerdo con tus preferencias.")

# Muestra los géneros disponibles y devuelve el seleccionado.
def pedir_genero():
    print("\nSelecciona un género:")
    print("1. Animación")
    print("2. Comedia")
    print("3. Romance")
    print("4. Suspenso")
    print("5. Ciencia ficción")

    genero = input("Escribe el número del género que prefieres: ").strip()

    # Valida que la respuesta sea un número del 1 al 5.
    while not genero.isdigit() or int(genero) < 1 or int(genero) > 5:
        print("Opción no válida. Intenta nuevamente.")
        genero = input("Escribe un número del 1 al 5: ").strip()

    genero = int(genero)

    # Convierte el número elegido en el nombre del género.
    if genero == 1:
        return "Animación"
    elif genero == 2:
        return "Comedia"
    elif genero == 3:
        return "Romance"
    elif genero == 4:
        return "Suspenso"
    else:
        return "Ciencia ficción"

# Pide la duración preferida y devuelve la opción seleccionada.
def pedir_duracion():
    print("\nSelecciona una duración:")
    print("1. Corta (menos de 1:30hr)")
    print("2. Media (entre 1:30hr y 2:hr)")
    print("3. Larga (más 2 hr)")

    duracion = input("Escribe el número de la duración que prefieres: ").strip()

    # Valida que la respuesta sea un número del 1 al 3.
    while not duracion.isdigit() or int(duracion) < 1 or int(duracion) > 3:
        print("Opción no válida. Intenta nuevamente.")
        duracion = input("Escribe un número del 1 al 3: ").strip()

    return int(duracion)

# Pide la calificación mínima que debe tener la película.
def pedir_calificacion():
    print("\nSelecciona la calificación mínima:")
    print("1. 6.0")
    print("2. 7.0")
    print("3. 8.0")

    calificacion = input("Escribe el número de la calificación mínima: ").strip()

    # Valida que la respuesta sea un número del 1 al 3.
    while not calificacion.isdigit() or int(calificacion) < 1 or int(calificacion) > 3:
        print("Opción no válida. Intenta nuevamente.")
        calificacion = input("Escribe un número del 1 al 3: ").strip()

    return int(calificacion)

# Convierte la duración en minutos a horas completas.
def calcular_horas(minutos):
    return minutos // 60

# Obtiene los minutos que sobran después de calcular las horas.
def calcular_minutos_restantes(minutos):
    return minutos % 60

# Muestra el nombre, género, duración y calificación de una película.
def mostrar_pelicula(nombre, genero, duracion, calificacion):
    horas = calcular_horas(duracion)
    minutos = calcular_minutos_restantes(duracion)

    print("\nPelícula recomendada:")
    print("Nombre:", nombre.title())
    print("Género:", genero)
    print("Duración:", horas, "h", minutos, "min")
    print("Calificación:", calificacion)

# Compara el género elegido por el usuario con el de la película.
def comparar_genero(genero_usuario, genero_pelicula):
    return genero_usuario.strip().lower() == genero_pelicula.strip().lower()

# Verifica si la duración de la película cumple con la opción elegida.
def comparar_duracion(duracion_usuario, duracion_pelicula):
    if duracion_usuario == 1:
        return duracion_pelicula < 90
    elif duracion_usuario == 2:
        return duracion_pelicula >= 90 and duracion_pelicula <= 120
    else:
        return duracion_pelicula > 120

# Verifica si la película alcanza la calificación mínima seleccionada.
def comparar_calificacion(calificacion_usuario, calificacion_pelicula):
    if calificacion_usuario == 1:
        return calificacion_pelicula >= 6.0
    elif calificacion_usuario == 2:
        return calificacion_pelicula >= 7.0
    else:
        return calificacion_pelicula >= 8.0

# Busca películas que coincidan con las preferencias del usuario.
def decidir_recomendacion(genero, duracion, calificacion, peliculas):
    encontro_pelicula = False
    contador = 0

    # Recorre la matriz y obtiene los datos de cada película.
    for pelicula in peliculas:
        nombre_actual = pelicula[0]
        genero_actual = pelicula[1]
        duracion_actual = pelicula[2]
        calificacion_actual = pelicula[3]

        # Compara los tres criterios con las preferencias del usuario.
        coincide_genero = comparar_genero(genero, genero_actual)
        coincide_duracion = comparar_duracion(duracion, duracion_actual)
        coincide_calificacion = comparar_calificacion(calificacion, calificacion_actual)

        # Si coinciden los tres criterios, muestra máximo tres películas.
        if coincide_genero and coincide_duracion and coincide_calificacion:
            if contador < 3:
                mostrar_pelicula(nombre_actual, genero_actual, duracion_actual,
                                 calificacion_actual)
                contador += 1
                encontro_pelicula = True

    # Si no hubo coincidencias en los tres criterios, busca películas
    # que coincidan exactamente en dos de ellos.
    if encontro_pelicula == False:
        print("\nNo encontramos una película que coincida con tus 3 preferencias.")
        print("Estas películas coinciden con 2 de tus preferencias:")

        encontro_dos = False
        contador = 0

        # Revisa nuevamente cada película y cuenta sus coincidencias.
        for pelicula in peliculas:
            nombre_actual = pelicula[0]
            genero_actual = pelicula[1]
            duracion_actual = pelicula[2]
            calificacion_actual = pelicula[3]

            coincidencias = 0

            if comparar_genero(genero, genero_actual):
                coincidencias += 1
            if comparar_duracion(duracion, duracion_actual):
                coincidencias += 1
            if comparar_calificacion(calificacion, calificacion_actual):
                coincidencias += 1

            # Si coincide exactamente en dos criterios, muestra máximo tres.
            if coincidencias == 2 and contador < 3:
                mostrar_pelicula(nombre_actual, genero_actual, duracion_actual,
                                 calificacion_actual)
                encontro_dos = True
                contador += 1

        # Informa si tampoco se encontraron películas con dos coincidencias.
        if encontro_dos == False:
            print("No encontramos películas que coincidan con tus preferencias.")

# Función principal que organiza la ejecución del programa.
def main():
    mostrar_bienvenida()
    opcion = ""

    while opcion != "3":
        print("\n========== CINEMATCH ==========")
        print("1. Buscar una película")
        print("2. Administrar películas")
        print("3. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            busqueda = "si"

            # Repite la búsqueda mientras el usuario quiera continuar.
            while busqueda == "si":
                genero = pedir_genero()
                duracion = pedir_duracion()
                calificacion = pedir_calificacion()

                decidir_recomendacion(genero, duracion, calificacion, peliculas)

                busqueda = input("\n¿Quieres buscar otra película? (si/no): ").strip().lower()

        elif opcion == "2":
            administrar_peliculas(peliculas)

        elif opcion == "3":
            print("\n¡Gracias por usar CineMatch!")

        else:
            print("\nOpción no válida. Intenta nuevamente.")

# Inicia el programa llamando a la función principal.
main()