frase= str(input('Escreva uma frase: ')).strip()

print('Na frase aparece {}X a letra A'.format(frase.upper().count('A')))
print('A primeira posição da letra A aparece em {}'.format(frase.upper().find('A')+1))
print('A ultima posição da letra A aparece em {}'.format(frase.upper().rfind('A')+1))