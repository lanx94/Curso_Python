import random

x=random.randint(1,99)
y=random.randint(1,99)
z=random.randint(1,99)

print('Numero 1 = {}'.format(x))
print('Numero 2 = {}'.format(y))
print('Numero 3 = {}'.format(z))

if x > y:
    if x > z:
        print('\no valor {} é o maior'.format(x))
    else:
        print('\nO valor {} é o maior'.format(z))

elif x < y:
    if y > z:
        print('\no valor {} é o maior'.format(y))
    else:
        print('\nO valor de {} é o maior'.format(z))
