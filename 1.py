mensaje='Bienvenidos'
mensaje+=' a'# es lo mismo a decir --> mensaje= mensaje+' a'
mensaje+=' Python'
print(mensaje)

#concatenacion de variables, durante la impresión en pantalla
mensaje1='\nBienvenidos'
mensaje2=' a'
mensaje3=' Python\n desde Skill Perú\n'
print('Impresion:', mensaje1+mensaje2+mensaje3+'Fin de la impresion')

#Buscar una subcadena dentro de otra cadena de texto
mensaje='Bienvenidos al curso de Python desde Skill'
subCadena=mensaje.find('Skill') #mi Variable camel Case o estilo camello
print('\nLa subcadena buscada está en la posición: ',subCadena)

#Extraer una subcadena de una cadena de texto
texto="Bienvenidos al curso de Python desde Skill"
sub_cadena=texto[24:42] #snake case o estilo serpiente mi_variable
print(sub_cadena)

#como comparar cadenas de texto
mensaje1='Hola' # un signo de igual = es caracter de asignación
mensaje2='Ola' #dos signos de igual == son caracteres de comparación
print('El resultado de la comparación de las cadenas es: ',mensaje1==mensaje2)