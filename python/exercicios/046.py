'''Desafio 046 aula 13
Faça um programa que mostre na tala uma contagem regressiva para o astouro de fogos de artificio,
 indo de 10 até 0. com uma pausa de 1 segundo entre eles.'''

import time
for c in range(10, -1,-1):
    print(c)
    time.sleep(1)
print('Feliz Ano Novo!')