'''aula 12
crie um programa que faça o computador jogar jokenpô com você.
'''
from random import choice
print('Vamos jogar jokenpô!!')
print('escreva apenas "pedra", "papel" ou "tesoura".')
escolha_pc = choice(['pedra', 'papel', 'tesoura'])
escolha = str(input('Pedra... papel.. tesoouura... '))
print(f'Computador = {escolha_pc}')
print(f'Você = {escolha}')

if escolha_pc == 'pedra' and escolha == 'papel' or escolha_pc == 'tesoura' and escolha == 'pedra' or escolha_pc == 'papel' and escolha== 'tesoura':
    print('\033[32mVocê venceu!')
elif escolha == 'pedra' and escolha_pc == 'papel' or escolha == 'tesoura' and escolha_pc == 'pedra' or escolha == 'papel' and escolha_pc== 'tesoura':
    print('\033[31mVOCÊ PERDEU')
elif escolha_pc == escolha:
    print('\033[34mEMPATE')
    
