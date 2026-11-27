'''Exercício Python 54: Crie um programa que leia o ano de nascimento de sete pessoas. No final,
 mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.'''


'''primerio criar laço perguntando nome e ano 7 vezes e verificar quantos e adicionar na variavel contadora'''
from datetime import date
maiores = 0
menores = 0
ano_atual = date.today().year

for c in range (0,7):
    nascimento = int(input('Qual seu ano de nascimento: '))
    idade = ano_atual - nascimento
    if idade >= 18:
        maiores += 1
    else:
        menores += 1
print(f'O número de menores de idade é {menores}.\nO número de maiores é {maiores}.')
