'''Exercício Python 57: Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores ‘M’ ou ‘F’. 
Caso esteja errado, peça a digitação novamente até ter um valor correto.'''

sexo = 'a'
while sexo != 'M' and sexo != 'F':
    p = str(input('Qual o seu sexo? [M/F] ')).strip().upper()[0]
    sexo = p
    if p != 'M' and p != 'F':
        print('Informe apenas letras válidas.')
    if p == "F":
        print('Feminino')
    if p == "M":
        print('Masculino')
print('fim')