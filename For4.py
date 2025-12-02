import time

frutas=['manzana','pera','durazno','uva','melón']
emojis = ['🍎', '🍐', '🍑', '🍇', '🍈']

#for fruta in frutas: --> PARA IMPRIMIR SOLO LAS FRUTAS 
#    time.sleep(0.7)
#    print(fruta) O print(f"{fruta}")

for fruta, emoji in zip(frutas, emojis):
    time.sleep(0.5)
    print(emoji,"<--->",fruta.upper())

#OTRA OPCION SERIA --> print(f"{emoji} - {fruta.upper()}")
#PARA MEJOR PERSONALIZACION POR SER MAS FLEXIBLE
# LOS 2 SIRVEN IGUAL

