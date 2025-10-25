print("=== Acceso a Área Protegida ===")

nombre = input("Ingrese su nombre de usuario: ")

CONTRASENA_CORRECTA = "3725"

contrasena = input("Ingrese la contraseña: ")

if contrasena == CONTRASENA_CORRECTA:
    print(f"Bienvenido {nombre}!")
else:
    print("Contraseña incorrecta. Acceso denegado.")
