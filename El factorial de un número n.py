numero = int(input("Ingresa un numero entero positivo: "))

if numero >= 0:
    factorial = 1
    contador = 1

    while contador <= numero:
        factorial *= contador
        contador +=1

    print(f"el factorial de {numero} es: {factorial}")
else:
    print("por favor, ingrese un numero entero positivo.")