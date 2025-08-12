n1=float(input('Digite o valor do produto: '))
n2=float(input('Digite o valor do desconto: '))

print('O valor do produto com {}% de desconto é de {}'.format(n2, n1*((100-n2)/100)))
print('O valor do produto com {}% de desconto é de {}'.format(n2, (n1-(n1*(n2/100)))))