contraseña_correcta = "Vejeta777"

while True:
    contraseña = input("Ingresa la contraseña: ")

    if contraseña == contraseña_correcta:
        print("¡Contraseña correcta! Acceso concedido.")
        break
    else:
        print("Contreaseña incorrecta. Intentelo de nuevo.\n")