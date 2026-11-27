'''aula 12
faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
- se ele ainda vai se alistar ao serviço militar.
- se é a hora de se alistar.
- se já passou do tempo de alistamento.

seu programa tambem devera mostrar o tempo que falta ou que passou do prazo.
'''
from datetime import date
print('Bem-Vindo ao alistamento militar!')

ano = int(input('insira seu ano de nascimento: '))
hoje = date.today()
atual = hoje.year

idade = atual - ano

if idade == 18:
    print('Você deve se alistar este ano!')
elif idade < 18:
    print(f'Ainda não é hora de se alistar, seu alistamento será apenas em {ano + 18}. Te aguardamos em breve!')
else:
    print(f'Já passou da hora de se alistar!!! Você deveria ter se alistado hà {idade - 18} anos, em {ano + 18}.')
