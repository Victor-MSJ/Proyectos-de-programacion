import math

print("=== Calculadora de Operaciones con Dos Números ===")

while True:
    try:
        num1 = float(input("Introduce el primer número: "))
        num2 = float(input("Introduce el segundo número: "))
        break
    except ValueError:
        print("Entrada inválida. Por favor, introduce solo números.")

print("""
Selecciona la operación que deseas realizar:
1. Suma
2. Resta
3. Multiplicación
4. División
5. Módulo o Resto
6. Raíz Cuadrada
7. Potencia
""")

opcion = input("Ingresa el número de la operación: ")

if opcion == "1":
    print(f"La suma es: {num1 + num2}")
elif opcion == "2":
    print(f"La resta es: {num1 - num2}")
elif opcion == "3":
    print(f"La multiplicación es: {num1 * num2}")
elif opcion == "4":
    if num2 != 0:
        print(f"La división es: {num1 / num2}")
    else:
        print("Error: no se puede dividir entre cero.")
elif opcion == "5":
    if num2 != 0:
        print(f"El módulo o resto es: {num1 % num2}")
    else:
        print("Error: no se puede calcular el módulo con divisor cero.")
elif opcion == "6":
    
    if num1 >= 0 and num2 >= 0:
        print(f"Raíz cuadrada de {num1}: {math.sqrt(num1)}")
        print(f"Raíz cuadrada de {num2}: {math.sqrt(num2)}")
    else:
        print("No se puede calcular la raíz cuadrada de un número negativo.")
elif opcion == "7":
    print(f"{num1} elevado a {num2} es: {num1 ** num2}")
else:
    print(" Opción no válida.")
