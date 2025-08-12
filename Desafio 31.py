x=float(input('Digite a quilometragem: '))

print('A corrida do usuario será de {} km'.format(x))

if x<=200:
    print('O valor da viagem será de R$ {:.2f}'.format(x*0.50))
else:
    print('O valor da viagem será de R$ {:.2f}'.format(x*0.45))