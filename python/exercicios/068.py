'''Exercício Python 68: Faça um programa que jogue par ou ímpar com o computador. 
O jogo só será interrompido quando o jogador perder, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.'''

import random
venceu = 0
print('Vamos jogar Par ou Impar')
while True:
    valor = int(input('Diga um valor: '))
    par_or_impar = str(input('Par ou Impar? [P/I]')).strip().upper()[0]
    choice_number_pc = random.randint(0,10)
    total = choice_number_pc + valor
    
    if total % 2 ==0:
        imparoupar = 'Par'
    else:
        imparoupar = 'Impar'
    print(f'Você jogou {valor} e o pc {choice_number_pc}. Total de {total} deu {imparoupar}')
    
    if par_or_impar == imparoupar.strip().upper()[0]:
        print('Você venceu!\nVamos jogar novamente...')
        venceu += 1
    else:
        break
print(f'Game over!!!! Você venceu {venceu} vezes.')
