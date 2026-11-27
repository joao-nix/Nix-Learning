'''Exercício Python 70: Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
A) qual é o total gasto na compra.

B) quantos produtos custam mais de R$1000.

C) qual é o nome do produto mais barato.
'''

preco_barato = 999999
nome_barato = 0
produto_mais_1000 = 0
total = 0

while True:
    produto = str(input('Qual o nome do produto: '))
    preco = float(input('Qual o preço do produto: '))
    total += preco
    if preco >1000:
        produto_mais_1000 += 1
    if preco <preco_barato:
        nome_barato = produto
        preco_barato = preco
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
print(f'O total gasto na compra foi de R${total:.2f}\n{produto_mais_1000} produtos custaram mais de R$1000,00\nO nome do produto mais barato é {nome_barato} e custou R${preco_barato:.2f}')
