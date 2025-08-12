#funções trigonometricas trabalham com o valor em radianos logo tem que converter graus para radianos, exemplo 45º equivale a pi/4 radianos, logo o valor que vai na formula é pi/4 rad

import math
ang=float(input('Digite o angulo: '))

print('O angulo {} tem:\n Seno = {:.3}\n Cosseno = {:.3}\n Tangente = {:.3}'.format(ang, math.sin(math.radians(ang)), math.cos(math.radians(ang)), math.tan(math.radians(ang))))