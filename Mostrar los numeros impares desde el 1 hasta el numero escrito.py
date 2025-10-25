numero = int(input("Ingresa un numero entero positivo: "))

if numero > 0:
    contador = 1
    print(f"Numeros impares desde 1 hasta {numero}:")

    while contador <= numero:
        if contador % 2 != 0:
            print(contador)
        contador += 1
else:
    print("por favor, Ingresa un numero entero positivo.")