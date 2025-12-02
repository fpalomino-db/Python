#El programa contiene un numero secreto que el usaurio debe adivinar
#tendrá 3 oportunidades
import random

numero_secreto= random.randint(1,9)
adivinado=False
intentos=0
quedan=3

print('Solo tienes 3 intentos')
while not(adivinado)and(intentos<3):# while (adivinado==False)
    dato=int(input('Adivina el numero (Es menor que 10): '))
    if(dato==numero_secreto):
        print('Felicitaciones, has adivinado el número...')
        adivinado=True
    else:#si no lo adivinó
        intentos+=1
        if(intentos==3):#si intentos ya llegó a 3
            print('Juego terminado...')
            print("El numero secreto era:", numero_secreto,", buena suerte a la proxima")
        else:#en caso que todavia no sea igual a 3
            print('Por favor intentalo de nuevo...')
            quedan-=1
            print(f'Te quedan {quedan} intentos')


secret_number = 777

print(
"""
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")
while True:
    numero=int(input("\nIngresa el numero que crees que es: "))
    if numero == secret_number:
        print(secret_number, "¡Bien hecho, muggle! Eres libre ahora.")
        break
    else:
        print("\n¡Ja, ja! ¡Estás atrapado en mi bucle hasta que adivines HIJO DE PUTA!")

