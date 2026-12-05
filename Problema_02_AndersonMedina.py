# ==============================================================================
# Nombre del estudiante : Anderson Javier Medina Pillimue
# Grupo                 : 797
# Programa              : Ingeniería de Sistemas
# Curso                 : Fundamentos de Programación (213022)
# Fase                  : Fase 5 - Evaluación Final POA
# Problema              : 2 - Promoción sobre el menú de un restaurante
# Código fuente         : autoría propia
# ==============================================================================
"""Aplica una promoción del 15 % a los productos de un menú.

El menú es una matriz donde cada fila tiene el formato
[Nombre del producto, Categoría, Precio base]. Un producto recibe el
descuento solo si pertenece a la categoría objetivo Y su precio base es
mayor que el umbral establecido.
"""

# ---------------------- Constantes de la promoción -----------------------------
# Porcentaje de descuento que exige el enunciado
PORCENTAJE_DESCUENTO = 15
# Categoría objetivo definida por defecto
CATEGORIA_OBJETIVO = "Plato fuerte"
# Umbral de precio por defecto: el precio base debe ser MAYOR que este valor
UMBRAL_PRECIO = 30000

# Posición de cada dato dentro de una fila de la matriz
COL_NOMBRE = 0
# Columna de la categoría
COL_CATEGORIA = 1
# Columna del precio base
COL_PRECIO = 2

# ---------------------- Datos iniciales: matriz del menú -----------------------
# Cada fila es [Nombre del producto, Categoría, Precio base en pesos]
MENU = [
    ["Bandeja paisa", "Plato fuerte", 32000],
    ["Ajiaco santafereño", "Plato fuerte", 28000],
    ["Sancocho de gallina", "Plato fuerte", 30000],
    ["Churrasco", "Plato fuerte", 42000],
    ["Empanadas (3 unidades)", "Entrada", 9000],
    ["Patacón con hogao", "Entrada", 12000],
    ["Limonada de coco", "Bebida", 8500],
    ["Jugo natural en agua", "Bebida", 6000],
    ["Postre de natas", "Postre", 9500],
]


def formato_pesos(valor):
    """Devuelve un valor en pesos con punto de miles, p. ej. 32000 -> '$32.000'."""
    # Formatea con coma de miles y la reemplaza por punto (convención colombiana)
    return "$" + f"{int(valor):,}".replace(",", ".")


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """Calcula el precio final de un producto según la promoción.

    Retorna el precio con 15 % de descuento si la categoría coincide con la
    categoría objetivo y el precio base es mayor que el umbral; en cualquier
    otro caso retorna el mismo precio base.
    """
    # Compara categorías sin importar mayúsculas ni espacios sobrantes
    misma_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    # Ambas condiciones deben cumplirse al mismo tiempo (operador and)
    if misma_categoria and precio_base > umbral:
        # Descuento = precio base x 15 / 100
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        # Precio final redondeado al peso
        return round(precio_base - descuento)
    # Si no se cumplen las condiciones se mantiene el precio base
    return precio_base


def obtener_categorias(menu):
    """Retorna la lista de categorías distintas del menú, en orden de aparición."""
    # Lista vacía donde se guardan las categorías sin repetir
    categorias = []
    # Recorre cada fila (producto) de la matriz
    for fila in menu:
        # Solo agrega la categoría si aún no está en la lista
        if fila[COL_CATEGORIA] not in categorias:
            # Agrega la categoría nueva
            categorias.append(fila[COL_CATEGORIA])
    # Devuelve las categorías encontradas
    return categorias


def leer_configuracion(menu):
    """Permite confirmar o cambiar la categoría objetivo y el umbral.

    Si el usuario presiona Enter se conservan los valores por defecto.
    Retorna la tupla (categoria_objetivo, umbral).
    """
    # Obtiene las categorías válidas a partir de la matriz
    categorias = obtener_categorias(menu)
    # Muestra las categorías numeradas desde 1
    print("Categorías del menú:")
    # Recorre las categorías con su posición
    for i in range(len(categorias)):
        # Imprime el número (i + 1) y el nombre de la categoría
        print(f"  {i + 1}. {categorias[i]}")

    # Valor por defecto de la categoría objetivo
    categoria_objetivo = CATEGORIA_OBJETIVO
    # Bandera que controla el ciclo de validación
    dato_valido = False
    # Repite hasta recibir una opción válida
    while not dato_valido:
        # Lee la opción como texto para poder detectar Enter vacío
        texto = input(f"Categoría objetivo (Enter = {CATEGORIA_OBJETIVO}): ").strip()
        # Enter vacío: se conserva la categoría por defecto
        if texto == "":
            # Termina el ciclo con el valor por defecto
            dato_valido = True
        # La opción debe ser un número entre 1 y la cantidad de categorías
        elif texto.isdigit() and 1 <= int(texto) <= len(categorias):
            # Toma la categoría elegida (índice = opción - 1)
            categoria_objetivo = categorias[int(texto) - 1]
            # Termina el ciclo
            dato_valido = True
        # Cualquier otro texto es inválido
        else:
            # Informa el error y el ciclo se repite
            print(f"  Error: digite un número entre 1 y {len(categorias)} "
                  "o presione Enter.")

    # Valor por defecto del umbral
    umbral = UMBRAL_PRECIO
    # Reinicia la bandera para validar el umbral
    dato_valido = False
    # Repite hasta recibir un umbral válido
    while not dato_valido:
        # Lee el umbral como texto
        texto = input(f"Umbral de precio en pesos (Enter = {UMBRAL_PRECIO}): ").strip()
        # Enter vacío: se conserva el umbral por defecto
        if texto == "":
            # Termina el ciclo con el valor por defecto
            dato_valido = True
        # Si no está vacío se intenta convertir a entero
        else:
            # Protege la conversión frente a textos no numéricos
            try:
                # Convierte el texto a número entero
                umbral = int(texto)
                # El umbral no puede ser negativo
                if umbral < 0:
                    # Informa el error de rango
                    print("  Error: el umbral no puede ser negativo.")
                # Umbral aceptado
                else:
                    # Termina el ciclo
                    dato_valido = True
            # El texto no representa un número entero
            except ValueError:
                # Informa el error de formato
                print("  Error: digite un número entero sin puntos (p. ej. 30000).")
    # Devuelve la configuración elegida
    return categoria_objetivo, umbral


def mostrar_informe(menu, categoria_objetivo, umbral):
    """Imprime nombre, precio base y precio final de cada producto, y un resumen."""
    # Encabezado del informe con las condiciones aplicadas
    print("\n" + "=" * 72)
    # Título del informe
    print("  INFORME DE PRECIOS CON PROMOCIÓN")
    # Condiciones de la promoción
    print(f"  {PORCENTAJE_DESCUENTO} % de descuento a «{categoria_objetivo}» "
          f"con precio base mayor que {formato_pesos(umbral)}")
    # Línea separadora
    print("=" * 72)
    # Títulos de las columnas alineados
    print(f"{'Producto':<26}{'Categoría':<14}{'Precio base':>12}"
          f"{'Precio final':>13}  Promo")
    # Línea bajo los títulos
    print("-" * 72)
    # Contador de productos con promoción
    productos_con_promo = 0
    # Acumulador del ahorro total si se compra una unidad de cada producto
    ahorro_total = 0
    # Recorre cada fila de la matriz del menú
    for fila in menu:
        # Toma el nombre del producto
        nombre = fila[COL_NOMBRE]
        # Toma la categoría del producto
        categoria = fila[COL_CATEGORIA]
        # Toma el precio base
        precio_base = fila[COL_PRECIO]
        # Calcula el precio final con la función del módulo
        precio_final = calcular_precio_final(categoria, precio_base,
                                             categoria_objetivo, umbral)
        # Si el precio cambió, el producto tuvo promoción
        if precio_final < precio_base:
            # Marca visible para la columna Promo
            marca = "Sí"
            # Cuenta el producto con promoción
            productos_con_promo += 1
            # Suma el ahorro de este producto
            ahorro_total += precio_base - precio_final
        # Sin promoción
        else:
            # Marca para productos sin descuento
            marca = "No"
        # Imprime la fila del informe con columnas alineadas
        print(f"{nombre:<26}{categoria:<14}{formato_pesos(precio_base):>12}"
              f"{formato_pesos(precio_final):>13}  {marca}")
    # Línea de cierre de la tabla
    print("-" * 72)
    # Resumen: cuántos productos recibieron la promoción
    print(f"Productos con promoción: {productos_con_promo} de {len(menu)}")
    # Resumen: ahorro total por una unidad de cada producto en promoción
    print(f"Ahorro total (una unidad de cada uno): {formato_pesos(ahorro_total)}")
    # Línea final
    print("=" * 72)


def main():
    """Punto de entrada: configura la promoción y muestra el informe."""
    # Título del programa
    print("=" * 72)
    # Nombre del sistema
    print("  RESTAURANTE - GESTIÓN DE PROMOCIONES DEL MENÚ")
    # Línea decorativa
    print("=" * 72)
    # Protege la lectura frente a Ctrl+C o fin de entrada
    try:
        # Pide (o confirma) la categoría objetivo y el umbral
        categoria_objetivo, umbral = leer_configuracion(MENU)
    # Si se interrumpe la entrada se usan los valores por defecto
    except (KeyboardInterrupt, EOFError):
        # Informa al usuario
        print("\nEntrada interrumpida: se usan los valores por defecto.")
        # Valores definidos en las constantes
        categoria_objetivo, umbral = CATEGORIA_OBJETIVO, UMBRAL_PRECIO
    # Genera el informe con la configuración elegida
    mostrar_informe(MENU, categoria_objetivo, umbral)


# Solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    # Inicia el programa
    main()
