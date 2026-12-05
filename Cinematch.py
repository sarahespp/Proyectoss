"""CineMatch: recomendador de películas. Entrega final."""

# Biblioteca para generar selecciones aleatorias.
import random

# Ruta del archivo de películas.
RUTA_ARCHIVO = "./peliculas.txt"


def cargar_peliculas():
    """Lee el archivo y construye la matriz de películas."""
    archivo = open(RUTA_ARCHIVO, "rt", encoding="utf-8")
    contenido = archivo.read()
    archivo.close()

    peliculas = []
    lineas = contenido.split("\n")

    # Separa los datos de cada película y los agrega a la matriz.
    for linea in lineas:
        if linea.strip():
            datos = linea.strip().split(",")
            nombre = datos[0]
            genero = datos[1]
            duracion = int(datos[2])
            calificacion = float(datos[3])

            peliculas.append([nombre, genero, duracion, calificacion])

    return peliculas


def guardar_peliculas(peliculas):
    """Guarda la matriz actualizada en el archivo de películas."""
    archivo = open(RUTA_ARCHIVO, "wt", encoding="utf-8")

    # Recorre la matriz y escribe cada película en una línea.
    for pelicula in peliculas:
        linea = (pelicula[0] + "," + pelicula[1] + ","
                 + str(pelicula[2]) + "," + str(pelicula[3]))
        archivo.write(linea + "\n")

    archivo.close()


def agregar_pelicula(peliculas):
    """Permite agregar una película nueva a la biblioteca."""
    print("\nAgregar una nueva película")

    nombre = input("Nombre de la película: ").strip().capitalize()
    genero = pedir_genero()

    duracion = input("Duración en minutos: ").strip()

    while not duracion.isdigit() or int(duracion) <= 0:
        print("Ingresa una duración válida.")
        duracion = input("Duración en minutos: ").strip()

    calificacion = input("Calificación (0 a 10): ").strip()

    while (not calificacion.replace(".", "", 1).isdigit()
           or float(calificacion) > 10):
        print("Ingresa una calificación válida.")
        calificacion = input("Calificación (0 a 10): ").strip()

    # Agrega los datos a la matriz.
    peliculas.append([nombre, genero, int(duracion), float(calificacion)])

    # Guarda la matriz actualizada en el archivo.
    guardar_peliculas(peliculas)

    print("\n¡Película agregada correctamente!")


def eliminar_pelicula(peliculas):
    """Permite eliminar una película de la biblioteca."""
    print("\nEliminar una película")

    # Muestra las películas disponibles.
    for i in range(len(peliculas)):
        print(i + 1, peliculas[i][0])

    numero = input(
        "\nEscribe el número de la película que deseas eliminar: "
    ).strip()

    # Valida que el número seleccionado exista.
    while (not numero.isdigit() or int(numero) < 1
           or int(numero) > len(peliculas)):
        print("Opción no válida. Intenta nuevamente.")
        numero = input(
            "Escribe el número de la película que deseas eliminar: "
        ).strip()

    numero = int(numero)

    # Elimina la película seleccionada de la matriz.
    pelicula_eliminada = peliculas.pop(numero - 1)

    # Actualiza el archivo con la matriz modificada.
    guardar_peliculas(peliculas)

    print("\nLa película", pelicula_eliminada[0],
          "fue eliminada correctamente.")


def administrar_peliculas(peliculas):
    """Muestra las opciones para administrar las películas."""
    opcion = ""

    while opcion != "3":
        print("\n===== ADMINISTRAR PELÍCULAS =====")
        print("1. Agregar película.")
        print("Agrega una película a nuestra biblioteca para que podamos "
              "\ntenerla en cuenta y recomendártela en futuras búsquedas.")
        print("2. Eliminar película.")
        print("Elimina una película de nuestra biblioteca si no te agrada "
              "\ny prefieres que no vuelva a aparecer entre nuestras "
              "recomendaciones.")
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


def mostrar_bienvenida():
    """Muestra el mensaje de bienvenida al usuario."""
    print("Bienvenido a CineMatch")
    print("Encuentra una película de acuerdo con tus preferencias.")


def pedir_genero():
    """Muestra los géneros disponibles y devuelve el seleccionado."""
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


def pedir_duracion():
    """Pide la duración preferida y devuelve la opción seleccionada."""
    print("\nSelecciona una duración:")
    print("1. Corta (menos de 1:30hr)")
    print("2. Media (entre 1:30hr y 2:hr)")
    print("3. Larga (más 2 hr)")

    duracion = input(
        "Escribe el número de la duración que prefieres: "
    ).strip()

    # Valida que la respuesta sea un número del 1 al 3.
    while not duracion.isdigit() or int(duracion) < 1 or int(duracion) > 3:
        print("Opción no válida. Intenta nuevamente.")
        duracion = input("Escribe un número del 1 al 3: ").strip()

    return int(duracion)


def pedir_calificacion():
    """Pide la calificación mínima que debe tener la película."""
    print("\nSelecciona la calificación mínima:")
    print("1. 6.0")
    print("2. 7.0")
    print("3. 8.0")

    calificacion = input(
        "Escribe el número de la calificación mínima: "
    ).strip()

    # Valida que la respuesta sea un número del 1 al 3.
    while (not calificacion.isdigit() or int(calificacion) < 1
           or int(calificacion) > 3):
        print("Opción no válida. Intenta nuevamente.")
        calificacion = input("Escribe un número del 1 al 3: ").strip()

    return int(calificacion)


def calcular_horas(minutos):
    """Convierte la duración en minutos a horas completas."""
    return minutos // 60


def calcular_minutos_restantes(minutos):
    """Obtiene los minutos que sobran después de calcular las horas."""
    return minutos % 60


def mostrar_pelicula(nombre, genero, duracion, calificacion):
    """Muestra el nombre, género, duración y calificación."""
    horas = calcular_horas(duracion)
    minutos = calcular_minutos_restantes(duracion)

    print("\nPelícula recomendada:")
    print("Nombre:", nombre.title())
    print("Género:", genero)
    print("Duración:", horas, "h", minutos, "min")
    print("Calificación:", calificacion)


def recomendar_aleatoria(peliculas):
    """Recomienda una película al azar de la biblioteca."""
    otra = "si"

    while otra == "si":
        # Selecciona una película al azar de la matriz.
        pelicula = random.choice(peliculas)

        mostrar_pelicula(pelicula[0], pelicula[1], pelicula[2],
                         pelicula[3])

        otra = input(
            "\n¿Quieres otra recomendación al azar? (si/no): "
        ).strip().lower()

        while otra != "si" and otra != "no":
            print("Opción no válida. Escribe si o no.")
            otra = input(
                "¿Quieres otra recomendación al azar? (si/no): "
            ).strip().lower()


def comparar_genero(genero_usuario, genero_pelicula):
    """Compara el género elegido con el de la película."""
    return (genero_usuario.strip().lower()
            == genero_pelicula.strip().lower())


def comparar_duracion(duracion_usuario, duracion_pelicula):
    """Verifica si la duración cumple con la opción elegida."""
    if duracion_usuario == 1:
        return duracion_pelicula < 90
    elif duracion_usuario == 2:
        return 90 <= duracion_pelicula <= 120
    else:
        return duracion_pelicula > 120


def comparar_calificacion(calificacion_usuario, calificacion_pelicula):
    """Verifica si la película alcanza la calificación mínima."""
    if calificacion_usuario == 1:
        return calificacion_pelicula >= 6.0
    elif calificacion_usuario == 2:
        return calificacion_pelicula >= 7.0
    else:
        return calificacion_pelicula >= 8.0


def decidir_recomendacion(genero, duracion, calificacion, peliculas):
    """Busca películas que coincidan con las preferencias."""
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
        coincide_calificacion = comparar_calificacion(calificacion,
                                                      calificacion_actual)

        # Si coinciden los tres criterios, muestra máximo tres
        # películas.
        if coincide_genero and coincide_duracion and coincide_calificacion:
            if contador < 3:
                mostrar_pelicula(
                    nombre_actual, genero_actual,
                    duracion_actual, calificacion_actual
                )
                contador += 1
                encontro_pelicula = True

    # Si no hubo coincidencias en los tres criterios, busca películas
    # que coincidan exactamente en dos de ellos.
    if not encontro_pelicula:
        print("\nNo encontramos una película que coincida "
              "con tus 3 preferencias.")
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

            # Si coincide exactamente en dos criterios, muestra máximo
            # tres.
            if coincidencias == 2 and contador < 3:
                mostrar_pelicula(
                    nombre_actual, genero_actual,
                    duracion_actual, calificacion_actual
                )
                encontro_dos = True
                contador += 1

        # Informa si tampoco se encontraron películas con dos
        # coincidencias.
        if not encontro_dos:
            print("No encontramos películas que coincidan "
                  "con tus preferencias.")


def main():
    """Organiza la ejecución del programa."""
    peliculas = cargar_peliculas()
    mostrar_bienvenida()
    opcion = ""

    while opcion != "4":
        print("\n========== CINEMATCH ==========")
        print("1. Buscar una película")
        print("2. Administrar películas")
        print("3. Recomendación de una película al azar")
        print("4. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            busqueda = "si"

            # Repite la búsqueda mientras el usuario quiera continuar.
            while busqueda == "si":
                genero = pedir_genero()
                duracion = pedir_duracion()
                calificacion = pedir_calificacion()

                decidir_recomendacion(genero, duracion, calificacion,
                                      peliculas)

                busqueda = input(
                    "\n¿Quieres buscar otra película? (si/no): "
                ).strip().lower()

        elif opcion == "2":
            administrar_peliculas(peliculas)

        elif opcion == "3":
            recomendar_aleatoria(peliculas)

        elif opcion == "4":
            print("\n¡Gracias por usar CineMatch!")
        else:
            print("\nOpción no válida. Intenta nuevamente.")


# Inicia el programa llamando a la función principal.
if __name__ == "__main__":
    main()

# Nuevas funciones incorporadas (API de Python) y explicación:
# - random.choice(seq): selecciona y devuelve un elemento al azar de una
#   lista no vacía (usada en recomendar_aleatoria).
# - str.capitalize() / str.title(): dan formato de mayúscula inicial a los
#   nombres de las películas al agregarlas y mostrarlas.
# - str.isdigit() / str.replace(old, new, count): validan que las entradas
#   numéricas (duración y calificación decimal) sean válidas antes de
#   convertirlas a int o float.
# - list.pop(index): elimina y devuelve el elemento en la posición indicada
#   de la matriz al borrar una película.
#
# Referencias (APA)
#
# 1. Referencias del API de Python
# - Python Software Foundation. (s. f.). random — Generate pseudo-random
#   numbers.
#   https://docs.python.org/3/library/random.html
# - Python Software Foundation. (s. f.). Built-in Functions.
#   https://docs.python.org/3/library/functions.html
# - Python Software Foundation. (s. f.). Built-in Types.
#   https://docs.python.org/3/library/stdtypes.html
#
# 2. Fuentes de información de las películas
# - What2C. (s. f.). Best animation movies.
#   https://what2c.tv/best/animation-movies
# - What2C. (s. f.). Best comedy movies.
#   https://what2c.tv/best/comedy-movies
# - IMDb. (s. f.). Romance movies.
#   https://www.imdb.com/list/ls072723203/?sort=user_rating%2Cdesc
# - IMDb. (s. f.). Top thriller movies.
#   https://www.imdb.com/search/title/?genres=thriller&groups=top_250
# - IMDb. (s. f.). Science fiction movies.
#   https://www.imdb.com/search/title/?genres=sci-fi
# - IMDb. (s. f.). School of Rock.
#   https://www.imdb.com/title/tt0332379/
# - Disney. (s. f.). Toy Story.
#   https://movies.disney.com/toy-story
