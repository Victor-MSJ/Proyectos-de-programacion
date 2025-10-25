print("=== Programa para saber cuál es el número mayor ===")

while True:
    try:
        num1 = float(input("Introduce el primer número: "))
        num2 = float(input("Introduce el segundo número: "))
        num3 = float(input("Introduce el tercer número: "))
        break
    except ValueError:
        print("Error: por favor, introduce solo números válidos.")

mayor = num1

if num2 > mayor:
    mayor = num2
if num3 > mayor:
    mayor = num3

print(f"El número mayor es: {mayor}")
