print("--- Sistema de Ventas de Pizzería 2026 ---")

precios =    [10000, 15000, 20000, 25000, 35000]
porciones =  [2, 4, 6, 8, 12]
nombres =    ["Pequeña", "Mediana", "Larga", "Familiar", "Extra Familiar"]

ventas_por_tipo = [0, 0, 0, 0, 0] 

total_ventas_dinero = 0
total_porciones_vendidas = 0

while True:
    try:
        num_clientes = int(input("\nIngrese la cantidad de clientes a atender en el día: "))
        if num_clientes > 0:
            break
        else:
            print("Error: Debe ingresar un número mayor a 0.")
    except ValueError:
        print("Error: Ingrese un número entero válido.")

for i in range(num_clientes):
    print(f"\n" + "-"*35)
    print(f"   Atendiendo al Cliente {i + 1}   ")
    print("-" *35)
    
    while True:
        print("\nMenú de Pizzas:")
        for j in range(5):
            print(f"{j + 1}. {nombres[j]} (${precios[j]} - {porciones[j]} porciones)")
        
        try:
            tipo = int(input("\nSeleccione el tipo de pizza (1-5): "))
            
            if 1 <= tipo <= 5:
                cantidad = int(input(f"¿Cuántas pizzas {nombres[tipo-1]} desea llevar?: "))
                
                if cantidad > 0:
                    indice = tipo - 1 
                    
                    ventas_por_tipo[indice] += cantidad
                    total_ventas_dinero += (precios[indice] * cantidad)
                    total_porciones_vendidas += (porciones[indice] * cantidad)
                    
                    print(f"-> Añadido con éxito: {cantidad} pizza(s) {nombres[indice]}.")
                    
                    while True:
                        algo_mas = input("\n¿Desea algo más para llevar? (S/N): ").strip().upper()
                        if algo_mas == 'SI':
                            break
                        elif algo_mas == 'NO':
                            break 
                        else:
                            print("Por favor, ingrese 'S' para Sí o 'N' para No.")
                    
                    if algo_mas == 'NO':
                        print(f"\n*** Orden del cliente {i + 1} finalizada ***")
                        break 
                        
                else:
                    print("Error: La cantidad debe ser mayor a 0.")
            else:
                print("Opción inválida. Seleccione un número del 1 al 5.")
                
        except ValueError:
            print("Error: Ingrese un número entero válido.")

print("\n" + "="*40)
print("       REPORTE FINAL DE VENTAS       ")
print("="*40)

print("Cantidad de pizzas vendidas por tipo:")
for i in range(5):
    print(f"- {nombres[i]}: {ventas_por_tipo[i]} unidad(es)")

print(f"\nPrecio total de las ventas: ${total_ventas_dinero}")
print(f"Número total de porciones vendidas: {total_porciones_vendidas}")
print("="*40)