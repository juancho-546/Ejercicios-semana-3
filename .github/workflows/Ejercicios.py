# 
while True:
    n = float(input("Ingresa un número (negativo para terminar): "))
    if n < 0:
        print("Número negativo: terminando.")
        break
    cuadrado = n * n
    print("El cuadrado de", n, "es", cuadrado)

# 
n = int(input("Ingresa un entero positivo: "))
if n <= 0:
    print("Debes ingresar un entero positivo.")
else:
    resultados = []
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        resultados.append(str(n))
    print(" ".join(resultados))

# 
pA = 25_000_000.0
pB = 18_900_000.0
anio = 2022
while pB <= pA:
    anio += 1
    pA *= 1.02
    pB *= 1.03
print(f"La población de B supera a A en el año {anio}.")
print(f"Población A ≈ {pA:,.0f}, Población B ≈ {pB:,.0f}")

# 
eps = 1.0
ultimo_valido = eps
while True:
    eps /= 2.0
    if 1.0 + eps == 1.0:
        break
    ultimo_valido = eps
print("Epsilon de máquina aproximado:", ultimo_valido)


#
for i in range(1, 101):
    print(i, "-> cuadrado:", i*i)

# 
for i in range(1, 1000, 2):
    print(i, end=" ")
print("\n---")
for i in range(2, 1001, 2):
    print(i, end=" ")
print()

# 
n = int(input("Ingresa n (>=2): "))
for i in range(n if n%2==0 else n-1, 1, -2):
    print(i)

# 
import math
n = int(input("Ingresa n (>=1): "))
for i in range(1, n+1):
    print(i, "->", math.factorial(i))

n = int(input("Ingresa n (>=1): "))
fact = 1
for i in range(1, n+1):
    fact *= i
    print(i, "->", fact)

#
n = int(input("Ingresa n (entero >=0): "))
resultado = 2 ** n
print("2^", n, "=", resultado)

#
n = int(input("Ingresa n (entero >=0): "))
x = float(input("Ingresa x (real): "))
print(f"{x}^{n} =", x ** n)

#
for base in range(1, 10):
    print(f"Tabla del {base}:")
    for j in range(1, 11):
        print(f"  {base} x {j} = {base * j}")
    print()
