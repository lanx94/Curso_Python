x=int(input('Digite um valor de 0 a 9999: '))

milhar= (x//1000) #correto
centena=  (x-(milhar*1000))//100
dezena= (x-((milhar*1000)+(centena*100)))//10
unidade = (x-(milhar*1000+centena*100+dezena*10))



print('a unidade é {}'.format(unidade))
print('a dezena é {}'.format(dezena))
print('a centena é {}'.format(centena))
print('O milhar é {}'.format(milhar)) 