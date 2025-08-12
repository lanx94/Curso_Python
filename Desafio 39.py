ano = int(input('Digite a sua data de nascimento: '))
idade = 2019-ano

if idade < 18:
    print('Não há a necessidade de alistamento ainda faltam {} anos para o alistamento!'.format(18-idade))
elif idade > 18:
    print('Você já passou da idade de se alistar. Você está atrasado {} anos'.format(abs(idade-18)))
else:
    print('Está na hora de se alistar! Procure o serviço de alistamento.')