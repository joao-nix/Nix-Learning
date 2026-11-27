'''Exercício Python 56: Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa, mostre: 
a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.'''

'''
    primeiro declarar variavel mais velho, declarar a soma das idades, contagem para mulher menos 20
'''

somaidade = 0
idademaisvelho = 0
maisvelho = 0
mulher_menos_20 = 0

for c in range (0,4):
    nome = str(input('Insira o nome: '))
    idade = int(input('Insira a idade: '))
    sexo = str(input('Insira se é Homem ou Mulher: ')).upper()
    somaidade = somaidade + idade
    if sexo == "HOMEM" and idade > idademaisvelho:
        maisvelho = nome
        idademaisvelho = idade
    elif sexo == "MULHER" and idade < 20:
        mulher_menos_20 += 1
print(f'A média da idade do grupo é de {somaidade/4} anos.\nO homem mais velho do grupo é o {maisvelho}.\nNo grupo tem {mulher_menos_20} mulheres com menos de 20 anos.')

