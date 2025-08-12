import math

Catopo=float(input('Digite o valor do cateto oposto: '))
CatAdj=float(input('Digite o valor do cateto adjacente: '))
hipo=math.hypot(Catopo,CatAdj)

print('A hipotenusa equivale a {:.3}'.format(hipo))