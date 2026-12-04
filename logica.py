# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
# Cambia el nombre por el del archivo CSV de tu base de datos.
# Los archivos están en la carpeta bases_de_datos.
# Para ver los nombres de las columnas, abre la app y, en Inicio,
# haz clic en "Ver una fila de la base de datos".

ARCHIVO = "vuelos_el_paso.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

# El nombre de la app y una frase que diga para qué sirve. Por ejemplo:
#   nombre_app = "Vuelos de El Paso a Dallas"
#   descripcion_app = "Qué vuelo reservar para llegar a tiempo a una junta en Dallas."
nombre_app = "Nombre de la app"
descripcion_app = "Una frase que diga para qué sirve la app."

# La persona para quien es la app: quién es y qué necesita decidir. Por ejemplo:
#   persona = "Mariana, ingeniera de procesos"
#   quien_es = "Trabaja en una maquiladora de Juárez y vuela seguido a Dallas para juntas."
#   decision = "Qué vuelo reservar para llegar a tiempo a la junta."
persona = "Nombre de la persona"
quien_es = "Quién es y en qué situación está."
decision = "Lo que necesita decidir."


# ==============================================================
# PREGUNTA 1
# ==============================================================

# Escribe tu pregunta. Por ejemplo: "¿Con qué aerolínea es más probable llegar a tiempo?"
pregunta_1 = "La pregunta"

# ---------- Funciones auxiliares ----------
# Si necesitas funciones que se usan en la respuesta o en la gráfica, escríbelas aquí,
# como en el logica.py de la app de ejemplo.




# ---------- Respuesta ----------
# Escribe el cálculo dentro de esta función y regresa la respuesta.
# Puedes crear funciones auxiliares y llamarlas dentro de esta función.
def calcular_respuesta_1():
    return "La respuesta"

respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica (opcional, puntos extra) ----------
# Si no vas a hacer la gráfica, deja la lista de opciones vacía: opciones_grafica_1 = []
# Una barra por cada opción que comparas. Por ejemplo, para comparar aerolíneas:
#   titulo_grafica_1 = "Porcentaje de vuelos que llegan a tiempo, por aerolínea"
#   opciones_grafica_1 = ["American", "Southwest"]
#   calcular_valores_grafica_1(opciones_grafica_1) regresa [76.3, 79.1]
titulo_grafica_1 = "Título de la gráfica"

# Las opciones que comparas: una barra por cada una.
opciones_grafica_1 = ["A", "B", "C"]

# Recibe las opciones y regresa la lista con el valor de cada una, en el mismo orden.
def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        # Calcula el valor que la gráfica debe mostrar para cada opción. Por ejemplo:
        #   valor = porcentaje_de_aerolinea(vuelos_dallas, opcion)
        valor = 10
        valores.append(valor)
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
# Un texto por paso, en orden. Por ejemplo:
#   "Se separaron los vuelos de El Paso a Dallas."
pasos_1 = [
    "El primer paso del cálculo.",
    "El segundo paso.",
    "El último paso.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

# Igual que en la pregunta 1.
pregunta_2 = "La pregunta"

# ---------- Funciones auxiliares ----------




# ---------- Respuesta ----------
def calcular_respuesta_2():
    return "La respuesta"

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_2 = "Título de la gráfica"

opciones_grafica_2 = []

def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
        # Calcula el valor que la gráfica debe mostrar para cada opción.
        valor = 10
        valores.append(valor)
    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "El primer paso del cálculo.",
    "El segundo paso.",
    "El último paso.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

# Igual que en la pregunta 1.
pregunta_3 = "La pregunta"

# ---------- Funciones auxiliares ----------




# ---------- Respuesta ----------
def calcular_respuesta_3():
    return "La respuesta"

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_3 = "Título de la gráfica"

opciones_grafica_3 = []

def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        # Calcula el valor que la gráfica debe mostrar para cada opción.
        valor = 10
        valores.append(valor)
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "El primer paso del cálculo.",
    "El segundo paso.",
    "El último paso.",
]
