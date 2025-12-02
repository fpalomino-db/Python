import os
import time

#MOSTRAREMOS LA TABLA DE MULTIPLICAR DE UN NUMERO INGRESADO POR EL USUARIO
def tabla_multiplicar(numero):
    for i in range(1,21):
        resultado=numero*i
        print(f"--> {numero} x {i} = {resultado} <--")



##numero=int(input("Ingresa el numero del que deseas obtener la tabla de multiplicar: "))
##print(f"La tabla de multiplicar del {numero} hasta el 20 es: ")
##print(tabla_multiplicar(numero))


#MOSTRAREMOS LA TABLA DE MULTIPLICAR DE UN NUMERO INGRESADO POR EL USUARIO
def tabla_dividir(numero):
    for i in range(1,21):
        resultado=numero/i
        print(f"--> {numero} / {i} = {resultado} <--")



print('---MENU DEL SISTEMA---'
          '\n1. Multiplicacion'
          '\n2. Division'
          '\n3. Salir del sistema')
opcion=int(input('Elige una opción del menu: '))

if opcion==1:
    numero=(int(input("Ahora ingresa el numero que deseas operar: ")))
    print(f"La tabla de multiplicar del {numero} hasta el 20 es: ")
    tabla_multiplicar(numero)
elif opcion==2:
    numero=(int(input("Ahora ingresa el numero que deseas operar: ")))
    print(f"La tabla de division del {numero} hasta el 20 es: ")
    print(tabla_dividir(numero))
elif opcion==3:
    respuesta=input('Estas seguro? (s/n): ')
    if respuesta.upper()=='S':
        print('Saliendo del sistema... Que tengas un buen resto de día')
        exit()
else:
    print("No ingresaste una de las opciones brindadas, por favor ingresa un valor")
    time.sleep(2)
    os.system('cls')