#Escreva um programa que pergunte o salário de um funcionário e calculo o valor do seu aumento:

#Para salários superiores R$ 1250,00 calcula um aumento de 10%
#Para salários inferiores ou iguais, o aumento é de 15%

x=float(input('Qual o salário do funcionário? '))

if x>1250:
    print('O ajuste salárial fica {:.2f}'.format(((x*0.10)+x)))
else:
    print('O ajuste salaria fica {:.2f}'.format(((x*0.15)+x)))