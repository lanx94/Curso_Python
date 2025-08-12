print("O cumputador está pensando em um numero de 1 a 5...."
      "O computador já pensou em um número..."
      "Você consegue adivinhar?")

import random

y=random.randint(1, 5)

x=int(input('Qual número o computador pensou? '))

if x==y:
      print('Você acertou!!!! '
           'Parabens!!')
else:
      print('Tente de novo')