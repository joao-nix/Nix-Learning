'''aula 12
A confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e 
mostre sua categoria, de acordo com a idade:

-Até 9 anos: mirim
- ate 14 anos: infantil
- ate 19 anos: junior
- ate 20 anos: sênior
- acima: master
'''
from datetime import date
nome = str(input('Insira o nome do atleta: '))
ano = int(input(f'Insira o ano de nascimento do atleta {nome}:'))
hoje = date.today().year
idade = hoje - ano

if ano <=9:
    print('MIRIM')
elif idade >=10 and idade <= 14:
    print('INFANTIL')
elif idade >=15 and idade <= 19:
    print('JUNIOR')
elif idade == 20:
    print('SÊNIOR')
else:
    print('MASTER')
    