#AULA 08 - Crie um program que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira.
#ex: digite um número: 6.127     O número 6.127 tem a parte inteira 6.

from math import trunc
n = float(input('Digite um número real: '))
print(f'A porção inteiro do número real {n} é {trunc(n)}.')
#a math.trunc mostra a porção inteira do numero

'''ou DA PRA FAZER ASSIM:
n = float(input('Digite um número real: '))
print(f'A porção inteiro do número real {n} é {int(n)}.')'''