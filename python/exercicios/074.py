'''Exercício Python 074: Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. 
Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.'''
import random
import time

listagem = ()
menor = 200 
maior = -1
aleatorio = 0

print('Vamos começar a listagem...')

for c in range (5):

    aleatorio = random.randint(0,100)
    if aleatorio > maior:
        maior = aleatorio
    if aleatorio < menor:
        menor = aleatorio

    listagem = listagem + (aleatorio,)
    
    
    time.sleep(1)
    print(listagem)
    
time.sleep(3)
print('Agora que temos a listagem completa... vamos ver qual o maior e o menor valor encontrado')
time.sleep(2)
print(f'MAIOR = {maior}\nMENOR = {menor}')
#print(f'MAIOR = {max(listagem)}\nMENOR = {min(listagem)}') dava pra fazer assim tbm, ai nao precisaria do if



