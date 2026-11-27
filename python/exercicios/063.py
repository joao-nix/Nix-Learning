'''Exercício Python 63: Escreva um programa que leia um número N inteiro qualquer e mostre na tela os N primeiros elementos de uma Sequência de Fibonacci. Exemplo:
0 – 1 – 1 – 2 – 3 – 5 – 8
'''

a = 0
b = 1
n_termos = int(input("insira o numero de primeiros elementos da sequencia que voce deseja ver: "))
c = 2
proximo = 0


if n_termos == 1:
    print('0')
elif n_termos == 2:
    print('0 -> 1 ->',end='')
else:
    print(f'{a} -> ', end='')
    print(f'{b} -> ', end='')
    while c != n_termos:
        proximo = a + b
        a = b
        b = proximo
        c += 1
        print(f'{proximo} -> ', end='')
print('fim')
