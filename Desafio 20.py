import random

aluno1 = str(input('Nome do primeiro Aluno: '))
aluno2 = str(input('Nome do segundo Aluno: '))
aluno3 = str(input('Nome do terceiro Aluno:'))
aluno4 = str(input('Nome do Quarto Aluno: '))

lista = [aluno1, aluno2, aluno3, aluno4]
random.shuffle(lista)

print('A ordem será: {}'.format(lista))

