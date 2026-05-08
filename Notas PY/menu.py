opcion = 0

while opcion != 4:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Saludar")
    print("2. Mostrar fecha")
    print("3. Sumar dos números")
    print("4. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        nombre = input("¿Cómo te llamas? ")
        print(f"Hola, {nombre}!")

    elif opcion == 2:
        print("Hoy es viernes 8 de mayo 2026")

    elif opcion == 3:
        a = int(input("Número 1: "))
        b = int(input("Número 2: "))
        print(f"Resultado: {a + b}")

    elif opcion == 4:
        print("¡Hasta luego!")

    else:
        print("Opción no válida")