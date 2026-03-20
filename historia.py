def menu_principal():
    opciones = ["1. Agregar producto", "2. Mostrar inventario", "3. Calcular subtotal", "4. Salir"]
    for opcion in opciones:
        print(opcion)
    eleccion = input("Seleccione una opción: ")
    try:
        eleccion = int(eleccion)
        if 1 <= eleccion <= 4:
            return eleccion
        else:
            print("Error: Opción no válida.")
            return menu_principal()
    except:
        print("Error: Entrada no válida.")
        return menu_principal()
