x=int(input('Digite um numero para saber se ele é par ou Impar: '))

print('O número que você digitou foi {}:'.format(x))

print('Resto é {}'.format(x%2))

if (x%2)==0:
    print('O numero {} é par!'.format(x))
else:
    print('O numero {} é impar!'.format(x))