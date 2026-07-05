while True:
    dato = input("Ingrese el número de VLAN (o 's' para salir): ")

    if dato.lower() == "s":
        print("Programa finalizado.")
        break

    if not dato.isdigit():
        print("Ingrese un número válido.")
        continue

    vlan = int(dato)

    if 1 <= vlan <= 1005:
        print("La VLAN pertenece al rango NORMAL.")

    elif 1006 <= vlan <= 4094:
        print("La VLAN pertenece al rango EXTENDIDO.")

    else:
        print("Número de VLAN fuera del rango permitido.")