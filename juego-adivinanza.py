

from operator import truediv
import random


numero_secreto = random.randint(0,101)
cant_min_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cant_min_intentos < cant_max_intentos:
    entrada = input("Introduce un número del 0 al 100: ") 
    numero= int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones has adivinado el número secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")

    cant_min_intentos +=1
if not cant_min_intentos < cant_max_intentos:
    print("Game over! No has podido adivinar dentro de los intentos permitidos")
