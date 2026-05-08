nota = float(input("Ingresa tu nota: "))

# if / elif / else
if nota >= 6.0:
    print("Aprobado")
elif nota >= 4.0:
    print("Recuperación")
else:
    print("Reprobado")

# Operadores de comparación
#  ==  igual           !=  distinto
#  >   mayor           <   menor
#  >=  mayor o igual   <=  menor o igual

# Operadores lógicos
edad = 17
tiene_permiso = True

if edad >= 18 or tiene_permiso:
    print("Puede entrar")

if edad >= 15 and edad <= 18:
    print("Es adolescente")