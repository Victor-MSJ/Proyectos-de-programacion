numero = int(input("ingresa un numero positivo: "))

if numero > 0:
    contador = 1
    while contador <= numero:
        print(contador)
        contador += 1

else:
    print("por favor, ingresa un numero entero positivo.")