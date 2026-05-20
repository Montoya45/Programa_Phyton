# Menú del restaurante
# Estudiante: Jonathan Alejandro Montoya
# Curso: Fundamentos de programación
# Fase 5 - Evaluación Final POA
menu = [

    # COMIDAS
    [1, "Hamburguesa Clásica", "Comidas", 25000],
    [2, "Pizza Personal", "Comidas", 32000],
    [3, "Perro Caliente", "Comidas", 18000],
    [4, "Salchipapa", "Comidas", 22000],
    [5, "Tacos Mexicanos", "Comidas", 27000],
    [6, "Lasagna", "Comidas", 35000],
    [7, "Pollo Broaster", "Comidas", 30000],
    [8, "Arroz Mixto", "Comidas", 28000],
    [9, "Sándwich Especial", "Comidas", 21000],
    [10, "Costillas BBQ", "Comidas", 45000],

    # BEBIDAS
    [11, "Gaseosa", "Bebidas", 7000],
    [12, "Jugo Natural", "Bebidas", 9000],
    [13, "Malteada", "Bebidas", 15000],
    [14, "Limonada", "Bebidas", 10000],
    [15, "Café", "Bebidas", 6000],
    [16, "Capuccino", "Bebidas", 12000],
    [17, "Té Frío", "Bebidas", 8000],
    [18, "Chocolate", "Bebidas", 11000],
    [19, "Batido de Fresa", "Bebidas", 14000],
    [20, "Agua Mineral", "Bebidas", 5000],

    # POSTRES
    [21, "Helado", "Postres", 18000],
    [22, "Cheesecake", "Postres", 28000],
    [23, "Brownie", "Postres", 16000],
    [24, "Tiramisú", "Postres", 30000],
    [25, "Flan", "Postres", 15000],
    [26, "Pie de Limón", "Postres", 26000],
    [27, "Waffles", "Postres", 24000],
    [28, "Crepes Dulces", "Postres", 29000],
    [29, "Churros", "Postres", 17000],
    [30, "Mousse de Chocolate", "Postres", 31000]
]

# Configuración de promoción
CATEGORIA_PROMOCION = "Postres"
UMBRAL_PRECIO = 20000
DESCUENTO = 0.15

# Lista para almacenar la factura
factura = []


def mostrar_menu():
    """Muestra el menú del restaurante."""

    print("\n==============================================================")
    print("                MENÚ DEL RESTAURANTE")
    print("==============================================================")
    print(f"{'ID':<5}{'PRODUCTO':<30}{'CATEGORÍA':<15}{'PRECIO'}")
    print("--------------------------------------------------------------")

    for producto in menu:
        print(
            f"{producto[0]:<5}"
            f"{producto[1]:<30}"
            f"{producto[2]:<15}"
            f"${producto[3]:,.0f}"
        )

    print("==============================================================")


def buscar_producto(id_producto):
    """Busca un producto dentro del menú por ID."""

    for producto in menu:
        if producto[0] == id_producto:
            return producto

    return None


def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final del producto aplicando
    descuento si cumple las condiciones.
    """

    if categoria == CATEGORIA_PROMOCION and precio_base > UMBRAL_PRECIO:

        descuento_aplicado = precio_base * DESCUENTO
        precio_final = precio_base - descuento_aplicado

    else:

        descuento_aplicado = 0
        precio_final = precio_base

    return precio_final, descuento_aplicado


def agregar_a_factura(nombre, cantidad, precio_unitario,
                       descuento, subtotal):
    """Agrega el producto comprado a la factura."""

    factura.append([
        nombre,
        cantidad,
        precio_unitario,
        descuento,
        subtotal
    ])


def mostrar_factura():
    """Muestra la factura final del cliente."""

    total_compra = 0

    print("\n==============================================================")
    print("                    FACTURA FINAL")
    print("==============================================================")

    for item in factura:

        nombre = item[0]
        cantidad = item[1]
        precio_unitario = item[2]
        descuento = item[3]
        subtotal = item[4]

        total_compra += subtotal

        print(f"\nProducto: {nombre}")
        print(f"Cantidad: {cantidad}")
        print(f"Precio unitario: ${precio_unitario:,.2f}")

        if descuento > 0:
            print(f"Descuento aplicado (15%): ${descuento:,.2f}")
        else:
            print("Descuento aplicado: No aplica")

        print(f"Subtotal: ${subtotal:,.2f}")

    print("\n==============================================================")
    print(f"TOTAL DE COMPRA: ${total_compra:,.2f}")
    print("==============================================================")


def solicitar_continuacion():
    """Valida si el usuario desea seguir comprando."""

    while True:

        continuar = input(
            "\n¿Desea seguir comprando? (s/n): "
        ).strip().lower()

        if continuar in ["s", "n"]:
            return continuar

        print("Entrada inválida. Debe ingresar únicamente 's' o 'n'.")


def main():
    """Control principal del sistema."""

    while True:

        mostrar_menu()

        try:

            id_producto = int(
                input("\nIngrese el ID del producto: ")
            )

            producto = buscar_producto(id_producto)

            if producto is None:
                print("Error: El producto no existe.")
                continue

            cantidad = int(
                input("Ingrese la cantidad: ")
            )

            # Validación de cantidad
            if cantidad <= 0:
                print("La cantidad debe ser mayor a cero.")
                continue

            if cantidad > 50:
                print("La cantidad máxima permitida es 50.")
                continue

            nombre = producto[1]
            categoria = producto[2]
            precio_base = producto[3]

            precio_final, descuento = calcular_precio_final(
                categoria,
                precio_base
            )

            subtotal = precio_final * cantidad

            agregar_a_factura(
                nombre,
                cantidad,
                precio_final,
                descuento,
                subtotal
            )

            print("\nProducto agregado correctamente a la factura.")

            continuar = solicitar_continuacion()

            if continuar == "n":
                break

        except ValueError:
            print("Entrada inválida. Debe ingresar valores numéricos válidos.")

    mostrar_factura()


# Programa principal
main()
