#aula10 escreva um program que faça o computador "pensar" em um número inteiro entre 0 e 5
#e peça para o usuario tentar descobrir qual foi o n escolhido. O programa devera escrever na tela
#se o usuario venceu ou perdeu.

import random

n = random.randint(0, 5)
e = int(input('Tente adivinhar qual número o computador pensou de 0 a 5: '))
if e == n:
    print('Parabens! Você venceu!')
else:
    print('Você perdeu!')
print(f'O número que o computador pensou foi {n}.')