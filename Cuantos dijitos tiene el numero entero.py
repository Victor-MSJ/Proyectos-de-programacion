numero = int(input("ingresa un numero entero positivo: "))

if numero > 0:
    contador = 0
    while numero > 0:
        numero //= 10 
        contador +=1
    print("el numero tiene", contador, "digitos.")
else:
    print("Por favor, Ingresar un numero positivo.")