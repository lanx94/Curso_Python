x=str(input('Digite seu nome completo: '))

print('O nome em maiúsculo fica: {}.'.format(x.upper()))
print('O nome em minúsculo fica: {}.'.format(x.lower()))
print('O número de caracteres considerando os espaços é: {}'.format(len(x)))
print('O número de caracteres sem considerar os espaços antes do nome: {}'.format(len(x.lstrip())))
print('O número de caracteres sem considerar os espaços depois do nome: {}'.format(len(x.rstrip())))
print('O número de caracteres sem considerar nenhum espaço: {}'.format(len(x.strip())))
print('O nome separado fica: {}'.format(x.split()))
div=x.split()
print('O seu nome dividido é:', div[0])

print('O numero de letras que tem seu nome é {}'.format((len(x))-x.count(' ')))

print('O seu primeiro nome é {}.'.format(div[0]))
print(len(div)) #Conta quantos 'nomes' tem no split

print('Seu primeiro nome tem {} letras'.format(len(div[0])))
