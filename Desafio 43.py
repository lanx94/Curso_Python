peso =  float(input('Digite seu peso em kg: '))
altura = float(input('Digite sua Altura em metros: '))

imc= peso/((altura)**2)

print ('Seu peso é {}'.format(peso))
print('Sua altura em m é {}'.format(altura))

if imc <18.5:
    print('Seu imc é {:.2f}'.format(imc))
    print('Você está abaixo do peso!')
elif 18.8<=imc<25:
    print('Seu imc é {:.2f}'.format(imc))
    print('Você está no peso ideal!')
elif 25<=imc<30:
    print('Seu imc é {:.2f}'.format(imc))
    print('Você está com sobrepeso!')
elif 30<=imc<40:
    print('Seu imc é {:.2f}'.format(imc))
    print('Você está com obesidade, procure um médico!')
elif imc>=40:
    print('Seu imc é {:.2f}'.format(imc))
    print('Você está com obesidade mórbida, procure um médico urgente.')