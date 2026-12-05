# Proyecto CineMatch
Repositorio para "Fundamentos de programación" agosto-diciembre 2026

Tema del proyecto: Recomendador de películas CineMatch

## Datos de identificación

- **Nombre:** Sarah Anaís Espinosa Porcayo
- **Matrícula:** A01711191
- **Materia:** Fundamentos de programación
- **Periodo:** agosto-diciembre 2026
- **Proyecto:** CineMatch, recomendador de películas

## Descripción del proyecto

Hoy existen tantas películas disponibles que elegir una puede tomar mucho tiempo. CineMatch es un programa en Python que ayuda a tomar esa decisión: pregunta al usuario qué género, duración y calificación mínima prefiere, y le recomienda hasta tres películas de su biblioteca que se ajusten a esas preferencias.

Si ninguna película cumple los tres criterios, el programa muestra hasta tres opciones que cumplan exactamente dos. El usuario también puede pedir una recomendación al azar cuando no sabe qué quiere ver, y administrar la biblioteca agregando o eliminando películas.

La biblioteca se guarda en el archivo `peliculas.txt`, donde cada línea contiene nombre, género, duración en minutos y calificación. Así, los cambios se conservan para la siguiente vez que se use el programa.

## ¿Por qué es interesante?

Elegí este proyecto porque me gustan mucho las películas, al igual que a muchas personas, pero a veces es difícil decidir cuál ver entre tantas opciones. Me parece interesante crear una herramienta que use la información que da el usuario para ayudarlo a encontrar una película de su agrado. Además, me permite aplicar lo aprendido en el curso: funciones, condicionales, ciclos, listas, matrices, validación de datos y manejo de archivos.

## ALGORITMO

### Entradas

- opcion_menu: número entero del 1 al 4
- genero: número entero del 1 al 5
- duracion: número entero del 1 al 3
- calificacion: número entero del 1 al 3
- opcion_administrar: número entero del 1 al 3
- nombre: cadena de texto (al agregar una película)
- minutos: número entero mayor que 0 (al agregar una película)
- puntuacion: número decimal de 0 a 10 (al agregar una película)
- numero_pelicula: número entero (al eliminar una película)
- respuesta: cadena de texto, "si" o "no"
- peliculas.txt: archivo con la biblioteca de películas

### Proceso

**1.** INICIO.\
**2.** LEER el archivo peliculas.txt y GUARDAR cada película en la matriz peliculas (nombre, género, duración, calificación).\
**3.** MOSTRAR el mensaje de bienvenida.\
**4.** MOSTRAR el menú principal: 1) Buscar una película, 2) Administrar películas, 3) Recomendación al azar, 4) Salir.\
**5.** PEDIR al usuario una opción y GUARDARLA en opcion_menu.\
**6.** SI opcion_menu es 1 (buscar):\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.1** MOSTRAR los géneros: 1) Animación, 2) Comedia, 3) Romance, 4) Suspenso, 5) Ciencia ficción.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.2** PEDIR genero. MIENTRAS no sea válido, volver a pedirlo.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.3** MOSTRAR las duraciones: 1) Corta (menos de 90 min), 2) Media (de 90 a 120 min), 3) Larga (más de 120 min).\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.4** PEDIR duracion. MIENTRAS no sea válida, volver a pedirla.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.5** MOSTRAR las calificaciones mínimas: 1) 6.0, 2) 7.0, 3) 8.0.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.6** PEDIR calificacion. MIENTRAS no sea válida, volver a pedirla.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.7** RECORRER la matriz y MOSTRAR las primeras 3 películas (como máximo) que cumplan los tres criterios.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.8** SI no se encontró ninguna:\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.8.1** INFORMAR que no hubo coincidencias completas.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.8.2** RECORRER la matriz y MOSTRAR hasta 3 películas que cumplan exactamente dos criterios.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.8.3** SI tampoco hay, MOSTRAR que no se encontraron películas.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.9** PREGUNTAR si desea buscar otra película.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**6.10** SI responde "si", REPETIR desde el paso 6.1. EN CASO CONTRARIO, REGRESAR al paso 4.\
**7.** SI opcion_menu es 2 (administrar):\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.1** MOSTRAR las opciones: 1) Agregar película, 2) Eliminar película, 3) Regresar.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.2** PEDIR opcion_administrar.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.3** SI es 1:\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.3.1** PEDIR nombre, genero, minutos y puntuacion, validando género, minutos y puntuación.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.3.2** AGREGAR la película a la matriz.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.3.3** GUARDAR la matriz en peliculas.txt.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.3.4** MOSTRAR un mensaje de confirmación.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4** SI es 2:\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4.1** MOSTRAR la lista numerada de películas.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4.2** PEDIR numero_pelicula. MIENTRAS no exista, volver a pedirlo.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4.3** ELIMINAR la película de la matriz.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4.4** GUARDAR la matriz en peliculas.txt.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.4.5** MOSTRAR un mensaje de confirmación.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.5** SI es 3, REGRESAR al paso 4.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.6** SI es otro valor, MOSTRAR "Opción no válida".\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**7.7** REPETIR desde el paso 7.1.\
**8.** SI opcion_menu es 3 (al azar):\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**8.1** SELECCIONAR una película al azar de la matriz.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**8.2** MOSTRAR su información.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**8.3** PREGUNTAR si desea otra recomendación. MIENTRAS la respuesta no sea "si" o "no", volver a preguntar.\
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;**8.4** SI responde "si", REPETIR desde el paso 8.1. SI responde "no", REGRESAR al paso 4.\
**9.** SI opcion_menu es 4, MOSTRAR un mensaje de despedida e IR al paso 11.\
**10.** SI es otro valor, MOSTRAR "Opción no válida". REGRESAR al paso 4.\
**11.** FIN.

### Salidas

- mensaje de bienvenida: cadena de texto
- menús y opciones: cadena de texto
- películas recomendadas: nombre, género, duración (horas y minutos) y calificación
- mensajes de confirmación, error o sin coincidencias: cadena de texto
- peliculas.txt actualizado: archivo de texto
- mensaje de despedida: cadena de texto

## Instrucciones de instalación

### Requisitos

- Python 3 instalado ([python.org/downloads](https://www.python.org/downloads/)).
- Git (opcional, solo para clonar el repositorio).

### Pasos

1. Verificar que Python esté instalado:

   ```bash
   python --version
   ```

   En macOS o Linux se usa `python3 --version`.

2. Obtener el proyecto con una de estas opciones:

   - **Clonar:** ejecutar los siguientes comandos en la terminal.

     ```bash
     git clone https://github.com/sarahespp/Proyectoss.git
     cd Proyectoss
     ```

   - **Descargar:** en la página del repositorio, seleccionar **Code > Download ZIP**, descomprimir el archivo y abrir una terminal en esa carpeta.

3. Comprobar que `Cinematch.py` y `peliculas.txt` estén en la misma carpeta.

### Dependencias

No se requiere instalar nada con `pip`. El programa solo usa el módulo `random` y funciones integradas, incluidos en Python.

## Instrucciones de ejecución

1. Abrir la terminal o consola.
2. Entrar a la carpeta del proyecto (la que contiene los archivos):

   ```bash
   cd ruta/de/la/carpeta
   ```

3. Ejecutar el programa.

   En Windows:

   ```bash
   python Cinematch.py
   ```

   En macOS o Linux:

   ```bash
   python3 Cinematch.py
   ```
   
## Funciones nuevas utilizadas

- `random.choice(seq)`: devuelve un elemento al azar de una lista no vacía.
- `str.capitalize()` y `str.title()`: ponen mayúscula inicial en los nombres.
- `str.isdigit()` y `str.replace()`: validan las entradas numéricas.
- `list.pop(indice)`: elimina y devuelve el elemento de esa posición.

## Referencias (APA)

### Documentación técnica y librerías

- Python Software Foundation. (s. f.). *random — Generate pseudo-random numbers*. https://docs.python.org/3/library/random.html
- Python Software Foundation. (s. f.). *Built-in functions*. https://docs.python.org/3/builtins/functions.html
- Python Software Foundation. (s. f.). *Built-in Types*. https://docs.python.org/3/builtins/stdtypes.html

### Fuentes de datos de películas

- Disney. (s. f.). *Toy Story*. https://movies.disney.com/toy-story
- IMDb. (s. f.). *Romance movies*. https://www.imdb.com/list/ls072723203/?sort=user_rating%2Cdesc
- IMDb. (s. f.). *School of Rock*. https://www.imdb.com/title/tt0332379/
- IMDb. (s. f.). *Science fiction movies*. https://www.imdb.com/search/title/?genres=sci-fi&num_votes=1000%2C&sort=user_rating%2Cdesc&title_type=feature
- IMDb. (s. f.). *Top thriller movies*. https://www.imdb.com/search/title/?genres=thriller&groups=top_250&sort=runtime%2Casc
- What2C. (s. f.). *Best animation movies*. https://what2c.tv/best/animation-movies
- What2C. (s. f.). *Best comedy movies*. https://what2c.tv/best/comedy-movies
