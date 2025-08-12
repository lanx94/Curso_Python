valor= float(input('Digite o valor da casa: '))
salario= float(input('Digite o seu salario: '))
anos= float(input('Digite em quantos anos você vai pagar a casa: '))

mensal= valor/(anos*12)
print('O valor mensal da prestação é R$ {:.2f}.'.format(mensal))

if mensal <= 0.3*salario:
    print('O emprestimo será aprovado.')
elif mensal >0.3*salario:
    print('O emprestimo será negado')