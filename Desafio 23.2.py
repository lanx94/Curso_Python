x=int(input('Digite um valor de 0 a 9999: '))

unidade = x//1 %10
dezena = x//10 %10
centena = x//100 %10
milhar = x//1000 %10

print('a unidade é {}'.format(unidade))
print('a dezena é {}'.format(dezena))
print('a centena é {}'.format(centena))
print('O milhar é {}'.format(milhar))