import random

x=random.randint(1,99)
y=random.randint(1,99)
z=random.randint(1,99)

if x>y>z:
    print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(x,y,z))
if x>z>y:
    print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(x,z,y))
if z>y>x:
    print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(z,y,x))
if z>x>y:
    print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(z,x,y))
if y>x>z:
    print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(y, x, z))
if y > z > x:
        print('Este é o Maior {}, este é o Médio {} , este é o menor {}'.format(y,z,x))