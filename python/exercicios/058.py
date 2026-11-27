'''Exercício Python 58: Melhore o jogo do DESAFIO 28 onde o computador vai “pensar” em um número entre 0 e 10. 
Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer.'''
#import random

#n = random.randint(0, 5)
#e = int(input('Tente adivinhar qual número o computador pensou de 0 a 5: '))
#if e == n:
#    print('Parabens! Você venceu!')
#else:
#    print('Você perdeu!')
#print(f'O número que o computador pensou foi {n}.')

import random

n_pensado = random.randint(0, 10)
n_palpites = 1
palpite = int(input('Tente adivinhar qual número o computador pensou de 0 a 10: '))
while palpite != n_pensado:
    n_palpites += 1
    palpite = int(input('Você ERROU!! Tente novamente: '))
print(f'PARABÉNS!! Finalmente acertou!\nO seu número de tentativas foi {n_palpites} vezes.')

