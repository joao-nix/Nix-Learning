'''AULA 12 Exercício Python 36: Escreva um programa para aprovar o empréstimo bancário para a compra de 
uma casa. Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar. 
A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.'''

print('SIMULE A APROVAÇÃO DO SEU EMPRÈSTIMO')
casa = float(input('Qual o valor da casa que você quer comprar? '))
salario = float(input('Qual o valor do seu salário? '))
anos = int(input('Em quantos anos pretende pagar? '))

excede = salario * 0.30
parcela = casa / (anos * 12) 

if parcela <= excede:
    print(f'O seu empréstimo no valor de R$ {casa:.2f} foi APROVADO com sucesso! e o valor das parcelas será de R$ {parcela:.2f}')
else:
    print(f'O seu empréstimo no valor de R$ {casa:.2f} foi NEGADO! pois o valor mensal de {parcela:.2f} excede 30% de seu salario atual.')
