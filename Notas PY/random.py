import random

# Número entre 1 y 10 (incluye ambos)
num = random.randint(1, 10)
print(num)

# Número entre 1 y 6 (dado)
dado = random.randint(1, 6)
print(f"Sacaste un {dado}")

# ---- Juego de adivinanza ----
secreto = random.randint(1, 100)
intentos = 0

print("Adivina el número (1-100)")

while True:
    guess = int(input("Tu número: "))
    intentos += 1

    if guess < secreto:
        print("Muy bajo")
    elif guess > secreto:
        print("Muy alto")
    else:
        print(f"Correcto en {intentos} intentos!")
        break   