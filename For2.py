#el programa lee un arreglo de números y se detiene la cantidad 
#de segundos que indica el número leído

import time

for i in [5,1,4,6,3,2,1]:
    print(f"Habrá una retardo de {i} segundos")
    for segundos in range(i, 0, -1):
        print(f"🕒 {segundos}...", end="\r", flush=True)
        time.sleep(1)
    print("✅ Retardo finalizado. Continuando...\n")

#import time
#for i in [5,1,4,6,3,2,1]:
#    print(f'Habrá una retardo de {i} segundos')
#   time.sleep(i)
