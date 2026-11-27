#AULA 07 - faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.

preco = float(input('Digite o preço do produto para calcular o valor com desconto: '))
desc = preco * 0.05
novo = preco - desc
print(f'O novo preço do produto é R${novo:.2f}. Você está economizando R${desc:.2f}.')