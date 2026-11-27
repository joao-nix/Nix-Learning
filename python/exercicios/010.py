#AULA 07 - Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
#considere us$1,00 = 3,27

dinheiro = float(input('Quantos reias você tem na carteira: R$'))
dolar = dinheiro / 3.27
print(f'Com seus R${dinheiro:.2f} reais você consegue comprar US${dolar:.2f} dólares.')