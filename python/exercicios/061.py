'''Exercício Python 61: Refaça o DESAFIO 51, lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos da progressão usando a estrutura while.
DESAFIO
O51
Desenvolva um programa que leia o primeiro termo a a razão de uma PA. 
No final. mostre os 10 primeiros termos dessa progressão.
termo = float(input('Insira o primeiro termo: '))
razao = float(input('Insira a razao: '))

for c in range(1,11):
    print(termo)
    termo += razao
'''

termo = int(input('Insira o primeiro termo: '))
razao = int(input('Insira a razao: '))
numero_de_termos = 0

while numero_de_termos != 10:
    print(f'{termo} -> ', end='')
    termo += razao
    numero_de_termos += 1
print('fim')