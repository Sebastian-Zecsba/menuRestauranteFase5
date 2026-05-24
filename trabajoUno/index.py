IVA = 0.19
RECARGO_LUJO = 0.05

precio = float(input("Ingrese el precio base del producto: "))

if precio <= 0:
    print("Error: el precio debe ser mayor que 0.")
else:
    print("Categorías disponibles:")
    print("1. Básico")
    print("2. Estándar")
    print("3. Lujo")

    categoria = input("Ingrese la categoría del producto: ").lower()

    if categoria == "basico" or categoria == "1":
        precio_final = precio

    elif categoria == "estandar" or categoria == "2":
        precio_final = precio + (precio * IVA)

    elif categoria == "lujo" or categoria == "3":
        precio_final = precio + (precio * IVA) + (precio * RECARGO_LUJO)

    else:
        print("Error: categoría inválida.")
        exit()

    print("El valor final del producto es:", precio_final)