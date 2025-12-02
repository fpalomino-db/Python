#El programa imprime un saludo de forma particular

import time
print('Imprimiremos la cadena de texto !Hola Mundo¡'
      '\nUtilizando el ciclo for')

for letra in '!Hola Mundo¡':
    time.sleep(1)
    print(letra, end=" ", flush=True)