VENTAS_POR_MES = {"enero": 1500, "febrero": 2200, "marzo": 1800}
LIMITE_BONO = 5000


def solicitar_datos():
    """Solicita un nombre y una cantidad al usuario."""
    nombre_vendedor = input("Ingrese su nombre: ")

    try:
        cantidad_nueva = int(input("Ingrese las ventas de abril: "))
    except:
        print("Entrada inválida, usando 0.")
        cantidad_nueva = 0

    return nombre_vendedor, cantidad_nueva


def agregar_ventas(datos_actuales, mes, monto):
    """Agrega un nuevo mes de ventas al diccionario."""
    datos_actuales[mes] = monto
    return list(datos_actuales.values())


def revisar_bono(ventas_totales, limite):
    """Verifica si el vendedor califica para un bono."""
    if ventas_totales > limite:
        monto_bono = ventas_totales * 0.10
        print(f"¡Felicidades! Gana un bono de: {monto_bono}")
    else:
        print("Siga esforzándose para el bono.")


contador = 1
while contador < 3:
    print(f"\n--- Iteración {contador} ---")
    contador += 1

    nombre_vendedor, cantidad_nueva = solicitar_datos()
    VENTAS_POR_MES_NUEVO = agregar_ventas(VENTAS_POR_MES, "abril", cantidad_nueva)

    total_anual = sum(VENTAS_POR_MES_NUEVO)

    try:
        revisar_bono(total_anual, LIMITE_BONO)
        print(f"Ventas de {nombre_vendedor}: {total_anual}.")
    except Exception as e:
        print("Ocurrió un problema en el cálculo final.")