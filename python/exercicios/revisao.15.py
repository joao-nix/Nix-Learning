'''02/09/2026
1. break

Faça um programa que fique pedindo números ao usuário.

Quando o usuário digitar 0, o programa deve parar.

Exemplo:

Digite um número: 10
10
Digite um número: 25
25
Digite um número: 8
8
Digite um número: 0

Programa encerrado.

Use:

while True:

e break.'''


n = 1
while True:
    n = int(input("Insira um numero: "))
    if n == 0:
        break
print('cabou')
