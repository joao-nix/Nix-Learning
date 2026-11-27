'''crie um programa que leia o nome de uma cidade e digite se ela começa ou nao com o nome "santo'''

city = str(input('Insira o nome de uma cidade: ')).upper

if 'SANTO' in city:
    print('Possúi a palavra Santo.')
else:
    print('Não tem.')