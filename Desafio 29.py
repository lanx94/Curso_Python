x=int(input("Digite a velocidade que você estava: "))

print('você estava a {} km/h'.format(x))

if x>80:
    print('Você está multado! o valor da multa é de R$ {}'.format((x-80)*7))
else:
    print("Você não foi multado")

