print("=== Generador de Tablas de Multiplicar ===")

while True:
    try:
        numero = int(input("Introduce el número del que deseas la tabla: "))
        limite = int(input("Introduce el límite de la tabla: "))
        break
    except ValueError:
        print("Error: introduce solo números enteros.")

print(f"\nTabla de multiplicar del {numero} hasta {limite}\n")

for i in range(1, limite + 1):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")

print("\nFin de la tabla.")
