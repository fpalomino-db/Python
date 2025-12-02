print('Exponentes:\n')
num=4
exponente=3
resultado=num**exponente
print('El resultado de la exponenciación es: ',resultado)

print('\n División entera:\n')
n1=10
n2=3
resultado=n1/n2
print('La parte entera de la división es:',resultado)

print('\nMódulo o resto de una división\n')
n2=3 #el resultado de la división da 0 cuando no hay fraccion y 1 si la hay
resultado=n1%n2
print('El módulo o resto de la división es: ',resultado)

#volveremos a manejar los operadores de asignación
num1=5
num2=2
print('La variable num1 vale: ',num1)
print('La variable num2 vale: ',num2)
num1+=num2 # num1=num1+num2
print('Usando el operador +=, num1 ahora vale',num1)
num1=5
num1-=num2
print('Usando el operador -=, num1 ahora vale', num1)
num1=5
num1*=num2
print('Usando el operador *= num1 ahora vale',num1)
num1=5
num1/=num2
print('Usando el operador /= num1 ahora vale',num1)

dato1=float(input('Escribe el primer número a sumar: '))
dato2=float(input('Escribe el segundo número a sumar: '))

r=dato1+dato2

print('El resultado de la suma es: ',r)