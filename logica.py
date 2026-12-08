# logica.py: cálculos y textos que muestra la app.
from datos import cargar

ARCHIVO = "precios_juarez.csv"
filas = cargar(ARCHIVO)

nombre_app = "Precios de tiendas en Ciudad Juárez"
descripcion_app = "Compara precios de productos y cambios de precio reportados en la base de PROFECO para Ciudad Juárez."
persona = "Pablo, un ciudadano promedio que se acaba de independizar y quiere comprar una casa"
quien_es = "Busca una zona donde vivir con precios accesibles y tiendas con precios estables."
decision = "Identificar las colonias con precios más bajos y las tiendas cuyos precios han cambiado menos."

# PREGUNTA 1
pregunta_1 = "¿En qué supermercado subió el precio de menos productos de la canasta básica?"
CADENAS = ["Bodega Aurrera", "Walmart", "Hipermercado Soriana", "Soriana Super", "S-Mart"]


def canasta_con_dos_precios():
    productos = []
    for fila in filas:
        if (fila["canasta_basica"] == "Sí" and fila["precio_2025"] is not None
                and fila["precio_2026"] is not None):
            productos.append(fila)
    return productos


def porcentaje_de_aumentos(productos, cadena):
    total = 0
    aumentos = 0
    for fila in productos:
        if fila["cadena"] == cadena:
            total += 1
            if fila["precio_2026"] > fila["precio_2025"]:
                aumentos += 1
    if total == 0:
        return 0
    return round(aumentos / total * 100, 1)


def calcular_respuesta_1():
    productos = canasta_con_dos_precios()
    mejor_cadena = CADENAS[0]
    menor = porcentaje_de_aumentos(productos, mejor_cadena)
    for cadena in CADENAS[1:]:
        porcentaje = porcentaje_de_aumentos(productos, cadena)
        if porcentaje < menor:
            menor = porcentaje
            mejor_cadena = cadena
    return mejor_cadena + " (" + str(menor) + "% de productos) "


respuesta_1 = calcular_respuesta_1()
titulo_grafica_1 = "Productos de la canasta que subieron de precio (%)"
opciones_grafica_1 = CADENAS


def calcular_valores_grafica_1(opciones):
    productos = canasta_con_dos_precios()
    valores = []
    for opcion in opciones:
        valores.append(porcentaje_de_aumentos(productos, opcion))
    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)
pasos_1 = [
    "Se usaron productos marcados como parte de la canasta básica con precios registrados en 2025 y 2026.",
    "Se compararon los cinco supermercados seleccionados.",
    "Para cada supermercado se calculó qué porcentaje de sus productos subió de precio.",
    "La respuesta es el supermercado con el porcentaje más bajo.",
]

# PREGUNTA 2
pregunta_2 = "¿En qué colonia se registró el menor precio promedio de la canasta básica en 2026?"
MINIMO_REGISTROS_COLONIA = 10


def canasta_con_precio_actual():
    productos = []
    for fila in filas:
        if fila["canasta_basica"] == "Sí" and fila["precio_2026"] is not None:
            productos.append(fila)
    return productos


def colonias_con_cobertura_suficiente(productos):
    conteos = {}
    for fila in productos:
        colonia = fila["colonia"]
        conteos[colonia] = conteos.get(colonia, 0) + 1
    opciones = []
    for colonia in conteos:
        if conteos[colonia] >= MINIMO_REGISTROS_COLONIA:
            opciones.append(colonia)
    return opciones


def promedio_precio_colonia(productos, colonia):
    suma = 0
    total = 0
    for fila in productos:
        if fila["colonia"] == colonia:
            suma += fila["precio_2026"]
            total += 1
    if total == 0:
        return 0
    return round(suma / total, 2)


def calcular_respuesta_2():
    productos = canasta_con_precio_actual()
    opciones = colonias_con_cobertura_suficiente(productos)
    if len(opciones) == 0:
        return "No hay suficientes datos"
    mejor_colonia = opciones[0]
    menor = promedio_precio_colonia(productos, mejor_colonia)
    for colonia in opciones[1:]:
        promedio = promedio_precio_colonia(productos, colonia)
        if promedio < menor:
            mejor_colonia = colonia
            menor = promedio
    return mejor_colonia + " ($" + str(menor) + " promedio)"


respuesta_2 = calcular_respuesta_2()
titulo_grafica_2 = "Precio promedio de la canasta por colonia en 2026 ($)"
opciones_grafica_2 = colonias_con_cobertura_suficiente(canasta_con_precio_actual())


def calcular_valores_grafica_2(opciones):
    productos = canasta_con_precio_actual()
    valores = []
    for opcion in opciones:
        valores.append(promedio_precio_colonia(productos, opcion))
    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)
pasos_2 = [
    "Se tomaron los productos de la canasta básica con precio registrado en 2026.",
    "Se calculó el precio promedio por colonia; se consideraron colonias con al menos 10 registros para evitar resultados basados en muy pocos productos.",
    "La respuesta es la colonia con el promedio más bajo. El promedio depende de los productos disponibles en cada colonia.",
]

# PREGUNTA 3
pregunta_3 = "¿Qué supermercado tuvo el menor cambio porcentual promedio de precios entre 2025 y 2026?"
CADENAS_CON_COMPARACION = ["Bodega Aurrera", "Walmart", "Hipermercado Soriana", "Soriana Super", "S-Mart"]


def cambio_promedio_porcentual(productos, cadena):
    suma = 0
    total = 0
    for fila in productos:
        if fila["cadena"] == cadena:
            precio_anterior = fila["precio_2025"]
            precio_actual = fila["precio_2026"]
            if precio_anterior is not None and precio_actual is not None and precio_anterior != 0:
                suma += (precio_actual - precio_anterior) / precio_anterior * 100
                total += 1
    if total == 0:
        return 0
    return round(suma / total, 2)


def calcular_respuesta_3():
    productos = canasta_con_dos_precios()
    mejor_cadena = CADENAS_CON_COMPARACION[0]
    menor_cambio = cambio_promedio_porcentual(productos, mejor_cadena)
    for cadena in CADENAS_CON_COMPARACION[1:]:
        cambio = cambio_promedio_porcentual(productos, cadena)
        if cambio < menor_cambio:
            mejor_cadena = cadena
            menor_cambio = cambio
    return mejor_cadena + " (" + str(menor_cambio) + "%)"


respuesta_3 = calcular_respuesta_3()
titulo_grafica_3 = "Cambio porcentual promedio de precios (2025 a 2026)"
opciones_grafica_3 = CADENAS_CON_COMPARACION


def calcular_valores_grafica_3(opciones):
    productos = canasta_con_dos_precios()
    valores = []
    for opcion in opciones:
        valores.append(cambio_promedio_porcentual(productos, opcion))
    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)
pasos_3 = [
    "Se compararon solo productos de la canasta básica con precio registrado en ambos años.",
    "Para cada producto y supermercado se calculó el cambio porcentual: (precio 2026 - precio 2025) / precio 2025 × 100.",
    "Se promediaron esos cambios por supermercado. Un resultado negativo indica que, en promedio, los precios bajaron.",
    "La respuesta es el supermercado con el menor cambio porcentual promedio.",
]
