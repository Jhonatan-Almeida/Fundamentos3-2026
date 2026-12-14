num1 = int(input('ingresa el primer numero: '))
num2 = int(input('ingresa el segundo numero: '))

resultado = num1 % num2 ## si no el resultado 0 es par y si es diferente de 0es impar

if resultado == 0:
    print(f'El numero {num1} es par')
else:
    print(f'El numero {num1} es impar')

