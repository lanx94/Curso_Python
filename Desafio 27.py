nome = str(input('Digite Seu Nome: ')).strip()

lista = nome.split()


print('O seu primeiro nome é {}'.format(lista[0]))
print('O seu ultimo nome é {}'.format(lista[len(lista)-1]))