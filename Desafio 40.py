nota1 = float(input('Digite a nota 1: '))
nota2 = float(input('Digite a nota 2: '))
media = (nota1+nota2)/2

print('A nota 1 é {}, a nota 2 é {}, a média equivale a {}'.format(nota1, nota2, media))

if media < 5:
    print('O aluno está reprovado!!!')
elif 5<=media<=6.9:
    print('Você está de recuperação!!!')
elif media>=7:
    print('Você está aprovado')