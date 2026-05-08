nombre = "ana paula"

# Métodos de string
print(nombre.upper())      # ANA PAULA
print(nombre.lower())      # ana paula
print(nombre.capitalize()) # Ana paula
print(nombre.title())      # Ana Paula
print(len(nombre))         # 9 (largo)

# Concatenar (unir)
apellido = "García"
completo = nombre + " " + apellido
print(completo)            # ana paula García

# f-string (forma moderna)
edad = 17
print(f"Hola, soy {nombre} y tengo {edad} años")

# Acceder a caracteres
print(nombre[0])           # a  (primer carácter)
print(nombre[-1])          # a  (último carácter)
print(nombre[0:3])         # ana (slice)