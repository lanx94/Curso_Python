import random

aluno1 = str(input('Nome do primeiro Aluno: '))
aluno2 = str(input('Nome do segundo Aluno: '))
aluno3 = str(input('Nome do terceiro Aluno:'))
aluno4 = str(input('Nome do Quarto Aluno: '))
aluno5 = str(input('Nome do quinto Aluno'))

lista=[aluno1, aluno2, aluno3, aluno4, aluno5]

print('Quem vai escrever a conclusão? {}'.format(random.choice(lista)))

