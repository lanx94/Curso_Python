#Desafio 35; Crie um programa que leia o comprimento de três retas e diga ao usuários
# se elas podem ou não formar um triangulo.

x = float(input('Digite o comprimento da primeira reta: '))
y = float(input('Digite o comprimento da segunda reta: '))
z = float(input('Digite o comprimento da terceira reta: '))

if x<(y+z) and x>(abs(y-z)):
    if y<(x+z) and y>(abs(x-z)):
        if z<(x+y) and z>(abs(x-y)):
            print('Os comprimentos satizfazem a condição de existência de um triangulo')
else:
    print('Os comprimento não satisfazem a condição de existência de um triangulo')