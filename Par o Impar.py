def solicitar_numero():
    while True:
        numero = input("Ingrese un número entero (positivo o negativo): ")
        
        if numero.lstrip("-").isdigit():  
            return int(numero)
        else:
            print("Entrada inválida. Solo se permiten números enteros. Inténtelo de nuevo.")

def determinar_paridad(numero):
    if numero % 2 == 0:
        print(f"El número {numero} es PAR.")
    else:
        print(f"El número {numero} es IMPAR.")

num = solicitar_numero()
determinar_paridad(num)
