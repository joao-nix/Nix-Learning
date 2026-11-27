'''Exercício Python 071: Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues. OBS:

considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.'''

print('-----Banco do NIX-----')
while True:
    valorsaque = float(input('Qual valor você quer sacar? R$'))

    notas_50 = valorsaque//50
    print(f'Total de {notas_50} cédulas de R$50')

    resto = valorsaque % 50

    notas_10 = resto // 10
    print(f'Total de {notas_10} cédulas de R$10')

    resto = resto % 10

    notas_1 = resto // 1
    print(f'Total de {notas_1} cédulas de R$1')

    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break