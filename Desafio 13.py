n1=int(input('Digite o valor do salário: '))
n2=float(input('Digite o aumento do salario em %: '))

print('O salário com o aumento de {}% é de {:.2f} Reais'.format(n2,(n1*(1+(n2/100)))))
print('O salário com o aumento de {}% é de {:.2f} Reais'.format(n2,(n1*(n2/100)+n1)))