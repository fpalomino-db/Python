#el programa imprimirá un saludo en forma particular

import time
print('Imprimiremos la cadena de texto ¡Hola Mundo! usando el ciclo for')

for letra in '¡Hola Mundo!':
    time.sleep(0.5)
    print(letra, end=" ", flush= True)