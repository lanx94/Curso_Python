x= int(input('Digite o numero 1: '))
y= int(input('Digite o numero 2: '))
z= int(input('Digite o numero 3: '))

if x > y:
    if x > z:
        print('o valor {} é o maior'.format(x))
    else:
        print('O valor {} é o maior'.format(z))

elif x < y:
    if y > z:
        print('o valor {} é o maior'.format(y))
    else:
        print('O valor de {} é o maior'.format(z))
