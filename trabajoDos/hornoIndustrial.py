print("--- Sistema de Monitoreo de Horno Industrial ---")

continuar = 1

while continuar == 1:
    try:
        temperatura = int(input("\nIngrese la temperatura del horno en °C (entero positivo): "))
        
        if temperatura < 0:
            print("Error: La temperatura debe ser un número positivo.")
            continue
            
    except ValueError:
        print("Error: Por favor ingrese un número entero válido.")
        continue

    if temperatura > 200:
        print("Resultado: Alerta: enfriamiento")
    elif temperatura < 180:
        print("Resultado: Alerta: calentamiento")
    else:
        print("Resultado: Temperatura óptima")

    while True:
        try:
            continuar = int(input("\n¿Desea continuar? (1: sí, 0: no): "))
            if continuar == 0 or continuar == 1:
                break
            else:
                print("Opción inválida. Ingrese 1 para continuar o 0 para salir.")
        except ValueError:
            print("Error: Debe ingresar el número 1 o el número 0.")

print("\nMonitoreo finalizado. ¡Buen turno!")