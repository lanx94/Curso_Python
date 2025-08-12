import random

x=random.randint(1, 99)
y=random.randint(1, 99)
z=random.randint(1, 99)


print('Os numeros sorteados foram x = {}, y = {}, e z = {}'.format(x, y, z))

if x<y and x<z:
    menor=x
if y<x and y<z:
    menor=y
if z<x and z<y:
    menor=z

if x>y and x>z:
    maior=x
if y>x and y>z:
    maior=y
if z>x and z>y:
    maior=z

print('O menor valor é {}'.format(menor))
print('O maior valor é {}'.format(maior))