'''DESAFIO aula 13
49
Rafaça o DESAFIO 009, mostrando a tabuada de um número que o usuário escolher,
 só que agora utilizando um laço for.
 #AULA 07 - faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada.

n = int(input('Qual número deseja ver a tabuada? '))
print(f'A tabuada de {n} é:')
print(f"{n} x 1 = ",n* 1)
print(f"{n} x 2 = ",n* 2)
print(f"{n} x 3 = ",n* 3)
print(f"{n} x 4 = ",n* 4)
print(f"{n} x 5 = ",n* 5)
print(f"{n} x 6 = ",n* 6)
print(f"{n} x 7 = ",n* 7)
print(f"{n} x 8 = ",n* 8)
print(f"{n} x 9 = ",n* 9)
print(f"{n} x 10 = ",n*10)
'''
n = int(input('Qual número deseja ver a tabuada? '))
for c in range(0,11):
    print(f'{n} x {c} = {n * c}')

