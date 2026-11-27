'''
AULA 10 escreva um programa que pergunte o salario de um funcionario e calcule o valor do seu aumento.
para salarios superiores a R$1250,00 calcule um aumento de 10%
para os inferiores ou iguais o aumento é de 15%
'''
print('Bom dia! Seja bem-Vindo ao calculo de aumento do setor de RH!')
nome = input('Qual funcionário deseja fazer o calculo? ')
salario = float(input(f'Qual o salario atual do funcionario {nome}: '))

if salario > 1250:
    aumento = salario * 0.10
else:
    aumento = salario * 0.15

print(f'O aumento de salário do funcionario {nome} foi de R$ {aumento:.2f} e seu salario total se tornou R$ {salario + aumento:.2f}.')