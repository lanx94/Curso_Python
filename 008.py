#emoji https://pypi.org/project/emoji/

import emoji

mãe=str('Mãe')
nome=str(input('Digite o Nome da mulher mais Linda do Mundo: '))
beijos=int(input('Digite o Numero de beijos que você quer enviar: '))

print('{:=^20}'.format(mãe))

print('Eu te amo {}'.format(nome))

print(emoji.emojize(':heart:', use_aliases=True))


print(emoji.emojize(' {} você é a melhor pessoa desse universo'.format(nome)))
print(emoji.emojize(':collision:', use_aliases=True))

print(emoji.emojize(' {} você merece {} beijos'.format(nome, beijos)))

