def calcular_precio_final(categoria_producto, precio_base, categoria_promocion, umbral_precio):
    """
    Función que calcula el precio final aplicando un 15% de descuento
    si el producto pertenece a la categoría objetivo y supera el umbral de precio.
    """
    if categoria_producto == categoria_promocion and precio_base > umbral_precio:
        precio_final = precio_base * 0.85
    else:

        precio_final = precio_base
        
    return precio_final

def main():

    CATEGORIA_OBJETIVO = "Postres"
    UMBRAL_PRECIO = 15000
    
    menu_restaurante = [
        ["Hamburguesa Suprema", "Plato Fuerte", 25000],
        ["Papas Nativas", "Entradas", 12000],
        ["Limonada de Coco", "Bebidas", 9500],
        ["Volcán de Arequipe", "Postres", 18000],
        ["Cheesecake de Frutos Rojos", "Postres", 14500],
        ["Filete de Mero", "Plato Fuerte", 32000]
    ]
    
    print("==========================================================")
    print("            INFORME DE PRECIOS - RESTAURANTE")
    print("==========================================================")
    print(f"Promoción activa: 15% de desc. en '{CATEGORIA_OBJETIVO}' con precio > ${UMBRAL_PRECIO}\n")
    
    for producto in menu_restaurante:

        nombre_producto = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        precio_final = calcular_precio_final(categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
        
        print(f"Producto:    {nombre_producto}")
        print(f"Categoría:   {categoria}")
        print(f"Precio Base: ${precio_base:,.2f}")
        print(f"Precio Final:${precio_final:,.2f}")
        print("-" * 58)

if __name__ == "__main__":
    main()