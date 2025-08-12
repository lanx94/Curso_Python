x=int(input('Digite um ano para saber se é bissexto ou não: '))

print('O ano digitado foi {}'.format(x))

if (x%100)==0:
     if (x%400) == 0:
         print('O ano é bissexto')
     else:
         print('O ano não é bissexto')

elif (x%4)==0:
    print('O ano é bissexto')

else:
    print('O ano não é bissexto')


print('explicação:')
print('O ano será bissexto quando ele for divisível por 4'
      '. O ano de 2012, por exemplo, é divisível por 4. Logo, é bissexto.')
print('Porém, quando for um ano centenário (ano 1900, por exemplo) essa regra não é válida.Aqui temos mais uma exceção: quando')
print('o ano centenário for divisível por 400, ele, contudo, também será bissexto')