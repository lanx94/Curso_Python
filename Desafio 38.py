x = int(input('Digite o primeiro valor:'))
y = int(input('Digite o segundo valor:'))

if x > y:
    print(' O valor {} é maior do que {}'.format(x, y))
elif x < y:
        print(' O valor {} é maior do que {}'.format(y, x))
else:
    print('Os valores {} e {} são iguais'.format(x,y))