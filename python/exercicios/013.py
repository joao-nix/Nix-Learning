#AULA 07 - faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.

salario = float(input('Insira o salário atual do funcionário: '))
aumento = salario * 0.15
novo = salario + aumento
print(f'O salário novo do funcionário é R${novo:.2f} e seu aumento foi de R${aumento:.2f}.')