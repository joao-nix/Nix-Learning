'''Ovos de páscoa
Uma entidade assistencial recebeu R$1.500,00 em doações para compra
de ovos de Páscoa. Um funcionário dessa entidade tem no carrinho de
compras uma quantidade de ovos, de vários tipos e tamanhos, que se
somados os valores provavelmente passe do montante doado. Então,
alguns desses ovos vão ficar no supermercado.
Acontece que o caixa do supermercado também quer participar desta
empreitada e disse que completará o valor necessário de apenas um item,
logo que o valor da compra passar do montante que a entidade tem para
gastar.
Faça um algoritmo que possibilite ir entrando, um a um, com vários itens
comprados, de tal forma que se interrompa conforme as condições
estabelecidas (cada item tem a quantidade e preço individual).
Informar quantos ovos serão comprados e quanto de dinheiro o caixa do
supermercado vai completar para o pagamento.'''

doacao = 1500
total = 0
valor = 0
quantidade = 0
total_ovos = 0

while total < 1500:
    valor = float(input('Qual o valor do ovo de pascoa? '))
    quantidade = int(input('Qual a quantidade de ovos de pascoa? '))
    total = total + (valor * quantidade)
    total_ovos = total_ovos + quantidade

completar = total - doacao

print(f'O total de ovos de pascoa comprados foi de {total_ovos} e o valor completado pelo caixa foi de R$ {completar:.2f}.')
