# range(n) → genera números del 0 al n-1
for i in range(5):
    print(i)           # 0 1 2 3 4

# range(inicio, fin)
for i in range(1, 6):
    print(i)           # 1 2 3 4 5

# range(inicio, fin, paso)
for i in range(0, 11, 2):
    print(i)           # 0 2 4 6 8 10

# Recorrer un string
palabra = "Python"
for letra in palabra:
    print(letra)       # P y t h o n

# Acumular suma
total = 0
for i in range(1, 6):
    total += i
print(f"Suma 1 al 5: {total}")   # 15