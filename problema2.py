def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final aplicando un descuento
    del 15% cuando se cumplen las condiciones.
    """

    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * 0.15
        return precio_base - descuento

    return precio_base


# Lista donde se almacenarán los productos
productos = []

print("=" * 60)
print("SISTEMA DE PROMOCIONES DEL RESTAURANTE")
print("=" * 60)

# Cantidad de productos
cantidad = int(input("\n¿Cuántos productos desea registrar?: "))

# Registro de productos
for i in range(cantidad):
    print(f"\n--- Producto {i + 1} ---")

    nombre = input("Nombre del producto: ")
    categoria = input("Categoría: ")
    precio = float(input("Precio base: "))

    productos.append([nombre, categoria, precio])

# Configuración de la promoción
print("\nCONFIGURACIÓN DE LA PROMOCIÓN")

categoria_objetivo = input(
    "Ingrese la categoría para aplicar el descuento: "
)

umbral = float(
    input("Ingrese el precio mínimo para aplicar el descuento: ")
)

# Resultados
print("\n" + "=" * 70)
print("RESULTADOS")
print("=" * 70)

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral
    )

    print(f"\nProducto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")

print("\nProceso finalizado correctamente.")
