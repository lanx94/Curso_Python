x= float(input('Digite o valor do produto: R$ '))

print('\n' + '='*10+ ' Condições de pagamento: ' + '='*20)

print('[0] À vista no dinheiro/cheque - 10% de desconto ')
print('[1] À vista no cartão - 5% de desconto ')
print('[2] Até 2x no cartão sem juros')
print('[3] Até 3x no cartão com 20% de juros')

lista =['A VISTA NO DINHEIRO/CHEQUE', 'À vista no cartão', '2x no cartão sem juros', '3x no cartão']

y= int(input('\n>>> '+'Escolha a forma a forma de pagamento: '))
print('A forma de pagamento foi {}'.format(lista[y]))



if y==0:
    print('O valor do produto será R$ {:.2f}'.format(x-x*0.10))
elif y==1:
    print('O valor do produto será R$ {:.2f}'.format(x - x * 0.05))
elif y==2:
    print('O valor do produto será R$ {:.2f} e será parcelado em 2x de R$ {}'.format(x, x/2))
elif y==3:
    print('O valor do produto será R$ {:.2f} e será parcelado em 3x de R$ {}'.format((x+x*0.20), (x+x*0.20) /3))


