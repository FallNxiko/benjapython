# # Tipos de variables
# nombre  = "Ana"          # string (texto)
# edad    = 17             # int (entero)
# nota    = 6.5            # float (decimal)
# aprobado = True          # bool (verdadero/falso)

# # Imprimir variables
# print(nombre)             # Ana
# print(edad)               # 17
# print(type(nota))         # <class 'float'>

# # Operaciones básicas
# suma  = 10 + 5            # 15
# resta = 10 - 3            # 7
# mult  = 4 * 3             # 12
# div   = 10 / 3            # 3.333...
# divE  = 10 // 3           # 3  (división entera)
# resto = 10 % 3            # 1  (módulo)

# -------------------------------------------------------------------------
# nombre = "ana paula"

# # Métodos de string
# print(nombre.upper())      # ANA PAULA
# print(nombre.lower())      # ana paula
# print(nombre.capitalize()) # Ana paula
# print(nombre.title())      # Ana Paula
# print(len(nombre))         # 9 (largo)

# # Concatenar (unir)
# apellido = "García"
# completo = nombre + " " + apellido
# print(completo)            # ana paula García

# # f-string (forma moderna)
# edad = 17
# print(f"Hola, soy {nombre} y tengo {edad} años")

# # Acceder a caracteres
# print(nombre[0])           # a  (primer carácter)
# print(nombre[-1])          # a  (último carácter)
# print(nombre[0:3])         # ana (slice)
# ---------------------------------------------------------------------------
# # Input básico (siempre es string)
# nombre = input("¿Cómo te llamas? ")
# print(f"Hola, {nombre}!")

# # Convertir a número
# edad  = int(input("¿Cuántos años tienes? "))
# nota  = float(input("¿Cuál es tu nota? "))

# print(f"Tienes {edad} años")
# print(f"Tu nota es {nota}")

# # Ejemplo: suma de dos números
# a = int(input("Número 1: "))
# b = int(input("Número 2: "))
# print(f"La suma es: {a + b}")
# ----------------------------------------------------------------------------
# nota = float(input("Ingresa tu nota: "))

# # if / elif / else
# if nota >= 6.0:
#     print("Aprobado")
# elif nota >= 4.0:
#     print("Recuperación")
# else:
#     print("Reprobado")

# # Operadores de comparación
# #  ==  igual           !=  distinto
# #  >   mayor           <   menor
# #  >=  mayor o igual   <=  menor o igual

# # Operadores lógicos
# edad = 17
# tiene_permiso = True

# if edad >= 18 or tiene_permiso:
#     print("Puede entrar")

# if edad >= 15 and edad <= 18:
#     print("Es adolescente")
# --------------------------------------------------------------------------------
# # While básico: contar del 1 al 5
# i = 1
# while i <= 5:
#     print(i)
#     i += 1       # i = i + 1

# # While con condición de salida
# clave = ""
# while clave != "1234":
#     clave = input("Ingresa la clave: ")
# print("Acceso correcto")

# # While con break
# while True:
#     numero = int(input("Número (0 para salir): "))
#     if numero == 0:
#         break           # sale del ciclo
#     print(f"Ingresaste: {numero}")

# print("Programa terminado")
# --------------------------------------------------------------------------------
# # range(n) → genera números del 0 al n-1
# for i in range(5):
#     print(i)           # 0 1 2 3 4

# # range(inicio, fin)
# for i in range(1, 6):
#     print(i)           # 1 2 3 4 5

# # range(inicio, fin, paso)
# for i in range(0, 11, 2):
#     print(i)           # 0 2 4 6 8 10

# # Recorrer un string
# palabra = "Python"
# for letra in palabra:
#     print(letra)       # P y t h o n

# # Acumular suma
# total = 0
# for i in range(1, 6):
#     total += i
# print(f"Suma 1 al 5: {total}")   # 15
# --------------------------------------------------------------------------------
