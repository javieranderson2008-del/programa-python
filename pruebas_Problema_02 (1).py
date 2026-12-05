# Pruebas unitarias de la función calcular_precio_final (Problema 2, Fase 5)
# Autor: Anderson Javier Medina Pillimue - Grupo 797
from Problema_02_AndersonMedina import calcular_precio_final, obtener_categorias, MENU

# Categoría objetivo y precio mayor que el umbral: 15 % de descuento
assert calcular_precio_final("Plato fuerte", 32000, "Plato fuerte", 30000) == 27200
# Precio IGUAL al umbral: no es mayor, se mantiene el precio base
assert calcular_precio_final("Plato fuerte", 30000, "Plato fuerte", 30000) == 30000
# Precio menor que el umbral: se mantiene el precio base
assert calcular_precio_final("Plato fuerte", 28000, "Plato fuerte", 30000) == 28000
# Otra categoría aunque supere el umbral: se mantiene el precio base
assert calcular_precio_final("Entrada", 45000, "Plato fuerte", 30000) == 45000
# La comparación de categorías ignora mayúsculas y espacios
assert calcular_precio_final("  plato FUERTE ", 40000, "Plato fuerte", 30000) == 34000
# Umbral 0: todo producto de la categoría con precio positivo recibe descuento
assert calcular_precio_final("Bebida", 8500, "Bebida", 0) == 7225
# La matriz tiene al menos 6 productos de categorías diferentes
assert len(MENU) >= 6 and len(obtener_categorias(MENU)) == 4
print("Todas las pruebas unitarias fueron superadas.")
