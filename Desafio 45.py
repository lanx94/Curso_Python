import random

x=random.randint(1, 3)
print('Bem vindo ao jogo JO-KEN-PO ')
print('[1] Papel\n'
      '[2] Pedra\n'
      '[3] Tesoura')
y=int(input('Digite sua escolha: \n'))

if x==1 and y==2 and y!=3:
    print('Você escolheu Pedra!')
    print('A maquina escolheu PAPEL')
    print('A maquina ganhou!')
elif x==1 and y!=2 and y==3:
    print('Você escolheu Tesoura!')
    print('A maquina escolheu PAPEL')
    print('Você ganhou!')
elif x==2 and y==1 and y!=3:
    print('Você escolheu papel!')
    print('A maquina escolheu Pedra')
    print('Você ganhou!')
elif x==2 and y!=1 and y==3:
    print('Você escolheu Tesoura!')
    print('A maquina escolheu Pedra')
    print('A maquina ganhou!')
elif x==3 and y==1 and y!=2:
    print('Você escolheu papel!')
    print('A maquina escolheu Tesoura')
    print('A maquina ganhou!')
elif x==3 and y!=1 and y==2:
    print('Você escolheu Tesoura!')
    print('A maquina escolheu Tesoura')
    print('Você ganhou!')
elif x==y:
    print('Deu empate')