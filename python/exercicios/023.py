'''faça um programa que leia um numero de 0 a 9999 e mostre na tela cada um dos digitos separados
exemplo
digite um numero: 1834
unidade:4
dezena:3
centena:8
milhar:1'''

num = str(input('Insira um número de 1 a 9999: ')).zfill(4)
print(f'unidade: {num[3]}\ndezena: {num[2]}\ncentena: {num[1]}\nmilhar: {num[0]}')