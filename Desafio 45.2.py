import random
import time

lista=('PEDRA', 'PAPEL', 'TESOURA')
computador=random.randint(0, 2)

print('='*30)
print('BEM VINDO AO JOGO DE JO-KEN-PO')
print('[0] PEDRA \n'
      '[1] PAPEL \n'
      '[2] TESOURA ')
print('='*30)
jogador = int(input('ESCOLHA UMA OPÇÃO: '))

print('JO...')
time.sleep(0.5)
print('KEN...')
time.sleep(0.5)
print('PO....')
time.sleep(0.5)

print('\nO COMPUTADOR ESCOLHEU {}'.format(lista[computador]))
print('O JOGADOR ESCOLHEU {}'.format(lista[jogador]))

if computador==0:
    if jogador==0:
         print('EMPATE')
    elif jogador==1:
        print('JOGADOR VENCEU')
    elif jogador==2:
        print('COMPUTADOR VENCEU')
elif computador==1:
    if jogador == 0:
        print('COMPUTADOR VENCEU')
    elif jogador ==1:
        print('EMPATE')
    elif jogador ==2:
        print('JOGADOR VENCEU')
elif computador==2:
    if jogador ==0:
        print('JOGADOR VENCEU')
    elif jogador ==1:
        print('COMPUTADOR VENCEU')
    elif jogador ==2:
        print('EMPATE')
else:
    print('Jogada inválida!')