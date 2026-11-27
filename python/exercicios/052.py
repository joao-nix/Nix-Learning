'''52 faça um programa que leia um número inteiro e diga se ele é ou não um número primo.'''
n = int(input('Insira um número inteiro: '))
dividiu = 0
for c in range(1, n+1):
    
    if  n % c == 0:
        dividiu += 1
if dividiu == 2:
    print('É um número PRIMO!')
else:
    print('Não é um número PRIMO!')
