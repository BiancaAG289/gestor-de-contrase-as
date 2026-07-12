import random

characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

while True:
    length = int(input("Introduce la longitud de la contraseña: "))
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("Tu contraseña generada es:", password)

    otra = input("¿Deseas generar otra contraseña? (s/n): ").lower()
    if otra != "s":
        print("¡Gracias por usar el Gestor de Contraseñas!")
        break