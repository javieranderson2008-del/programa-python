# Fase 5 – Evaluación Final POA · Problema 2: promoción sobre el menú de un restaurante

**Estudiante:** Anderson Javier Medina Pillimue · **Grupo:** 797 · **Programa:** Ingeniería de Sistemas
**Curso:** Fundamentos de Programación (213022) – UNAD

## Descripción

El programa guarda el menú de un restaurante en una matriz con filas de la forma
`[Nombre del producto, Categoría, Precio base]` y aplica un **15 % de descuento** a los productos que
cumplen **al mismo tiempo** dos condiciones:

1. pertenecen a la categoría objetivo (por defecto, *Plato fuerte*), y
2. tienen un precio base **mayor** que el umbral (por defecto, $30.000).

Los demás productos conservan su precio base. Al final se muestra el nombre, el precio base y el precio
final de cada producto, junto con un resumen de los productos en promoción y del ahorro total.

## Archivos

| Archivo | Contenido |
|---|---|
| `Problema_02_AndersonMedina.py` | Solución, documentada línea por línea |
| `pruebas_Problema_02.py` | Pruebas unitarias de la función `calcular_precio_final` |

## Cómo ejecutarlo

```bash
python Problema_02_AndersonMedina.py      # presione Enter dos veces para usar los valores por defecto
python pruebas_Problema_02.py             # ejecuta las pruebas
```

Requiere Python 3.8 o superior; no usa librerías externas.
