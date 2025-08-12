ano = int(input('Digite o Ano que você quer saber se é bissexto: '))

if (ano%4)==0 and ano%100 !=0 or ano%400==0:
    print('O ano {} é bissexto'.format(ano))
else:
    print('O ano {} não é bissexto'.format(ano))

""""O ano será bissexto quando ele for divisível por 4. O ano de 2012, por exemplo
, é divisível por 4. Logo, é bissexto.Porém, quando for um ano centenário (ano 1900, por exemplo)
 essa regra não é válida.Aqui temos mais uma exceção: quando
o ano centenário for divisível por 400, ele, contudo, também será bissexto"""