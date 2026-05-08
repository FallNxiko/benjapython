# While básico: contar del 1 al 5
i = 1
while i <= 5:
    print(i)
    i += 1       # i = i + 1

# While con condición de salida
clave = ""
while clave != "1234":
    clave = input("Ingresa la clave: ")
print("Acceso correcto")

# While con break
while True:
    numero = int(input("Número (0 para salir): "))
    if numero == 0:
        break           # sale del ciclo
    print(f"Ingresaste: {numero}")

print("Programa terminado")