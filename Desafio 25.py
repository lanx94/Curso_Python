nome=str(input('Digite seu nome: ')).strip()
print('Seu nome é {:=^50}'.format(nome))
print('Seu nome tem silva? {}'.format('SILVA' in nome.upper()))
