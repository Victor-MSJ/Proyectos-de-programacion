n = int(input("Ingresa la cantidad de terminos de la serie de fibonacci: "))

if n > 0:
    a, b = 0, 1
    print("Serie de fibonacci:")
    for i in range(n):
        print(a)
        a, b = b, a + b
else:
    print("por favor, ingresa un numero entero positivo.")