frase = 'Curso em Video Python'

#Fatiar
print(frase[3]) #3 digito PS: começa do zero
print(frase[1])
print(frase[4:13]) #Sequência
print(frase[:13]) #do inicio a uma posição x
print(frase[5:]) #de uma posição ao fim

frase2 = 'Palmeiras meu orgulho é você'
print(frase2[::2]) #Pulando de 2 em 2

print("""\nrevestimento utilizando o residuo de corte de metal
deve ser um material ferromagético para que tal permita 
a interação ima - fibra""") #Utilizado para grandes textos

print(frase.count('o')) #Contar quantas vezes tem o 'o'
print(frase.upper().count('O')) #Primeiro passa os 'O' Para maisculo e depois conta
print(len(frase)) #Conta quantos caracteres tem

frase3 = '     Palmeiras meu orgulho é você        '
print(len(frase3))
print(len(frase.strip()))
print(len(frase.lstrip()))
print(len(frase.rstrip()))

print(frase3.replace('Palmeiras', 'Mãe')) #Replace troca palavra do texto



print(frase3)
frase3=frase3.replace('Palmeiras', 'Pai') #Atribuir outro nome a uma palavra
print(frase3)


print('Pai' in frase3) #Saber se tem um palavra em uma frase


print(frase3.find('você')) #Resultado Significa que ta na posição zero


print(frase3.split()) #escrever a frase dividida

dividido = frase3.split()
print(dividido)
print(dividido[0]) #Print primeira palavra da dividido 0

print(dividido[2][3]) #pega o dividido 2 e mostre a letra 3