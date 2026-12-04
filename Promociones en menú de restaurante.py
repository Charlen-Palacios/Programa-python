# ==================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Asignatura: Fundamentos de Programación
# Estudiante: Charlen Alberto Palacios Ibargüen
# Fecha: Noviembre 2026
# Problema 2: Promociones en menú de restaurante
# ==================================================

# ----------------------
# MATRIZ DE PRODUCTOS
# Formato: [Nombre, Categoría, Precio Base]
# ----------------------
menu = [
    ["Sopa de verduras", "Entrante", 12500],
    ["Ensalada César", "Entrante", 15000],
    ["Bistec a la parrilla", "Plato Fuerte", 38000],
    ["Pescado frito con arroz", "Plato Fuerte", 32000],
    ["Pastel de chocolate", "Postre", 14000],
    ["Helado de vainilla", "Postre", 8500]
]

# ----------------------
# PARÁMETROS DE LA PROMOCIÓN
# ----------------------
CATEGORIA_OBJETIVO = "Plato Fuerte"   # Categoría que recibe descuento
UMRAL_PRECIO = 35000                  # Precio mínimo para aplicar descuento
DESCUENTO = 0.15                      # 15% de descuento

# ----------------------
# FUNCIÓN: Calcular precio final
# Descripción: Aplica descuento si se cumplen las dos condiciones
# ----------------------
def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final de un producto aplicando descuento
    solo si pertenece a la categoría objetivo y supera el umbral establecido.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMRAL_PRECIO:
        descuento_aplicado = precio_base * DESCUENTO
        precio_final = precio_base - descuento_aplicado
        return precio_final, True  # True = sí se aplicó descuento
    else:
        return precio_base, False   # False = no hubo descuento

# ----------------------
# FUNCIÓN: Mostrar resultados
# Descripción: Recorre la matriz y muestra la información formateada
# ----------------------
def mostrar_menu_con_promociones():
    print("=" * 65)
    print("                MENÚ DEL RESTAURANTE — PROMOCIONES")
    print("=" * 65)
    print(f" Promoción vigente: 15% de descuento en '{CATEGORIA_OBJETIVO}'")
    print(f"   para productos con precio base mayor a ${UMRAL_PRECIO:,}")
    print("-" * 65)
    print(f"{'NOMBRE DEL PRODUCTO':<25} {'CATEGORÍA':<15} {'PRECIO BASE':>12} {'PRECIO FINAL':>14} {'DESCUENTO':>10}")
    print("-" * 65)

    # Recorremos cada producto de la matriz
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamamos a la función para calcular
        precio_final, aplico_descuento = calcular_precio_final(categoria, precio_base)

        # Formateamos para mostrar
        precio_base_str = f"${precio_base:,.0f}"
        precio_final_str = f"${precio_final:,.0f}"
        etiqueta_descuento = " APLICADO" if aplico_descuento else " NO"

        print(f"{nombre:<25} {categoria:<15} {precio_base_str:>12} {precio_final_str:>14} {etiqueta_descuento:>10}")

    print("=" * 65)
    print(" Fin del listado de productos")
    print("=" * 65)

# ----------------------
# EJECUCIÓN DEL PROGRAMA
# ----------------------
if __name__ == "__main__":
    mostrar_menu_con_promociones()