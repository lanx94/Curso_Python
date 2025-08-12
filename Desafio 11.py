n1=float(input('Digite a altura da parede: '))
n2=float(input('Digite a Largura da parede: '))
n3 = float(input('Digite o rendimento da tinta: '))

print('A área da sua parede é de {:.2f} \n e você vai precisar de {:.2f} Litros de tinta'.format((n1*n2), ((n1*n2)/n3)))