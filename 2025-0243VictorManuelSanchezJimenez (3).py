print("=== Conversor de Temperaturas ===")
print("""
Selecciona una opción:
1. Convertir de Fahrenheit a Celsius
2. Convertir de Celsius a Fahrenheit
""")

opcion = input("3Elige una opción (1 o 2): ")

if opcion == "1":
    try:
        fahrenheit = float(input("Introduce la temperatura en Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"{fahrenheit}°F equivalen a {celsius:.2f}°C")
    except ValueError:
        print("Error: introduce un valor numérico válido.")

elif opcion == "2":
    try:
        celsius = float(input("Introduce la temperatura en Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"{celsius}°C equivalen a {fahrenheit:.2f}°F")
    except ValueError:
        print("Error: introduce un valor numérico válido.")

else:
    print("Opción no válida. Debes elegir 1 o 2.")
