'''01/09/2026
4. Desafio 👀

Faça um programa que fique pedindo números ao usuário.

Ele deve continuar enquanto o número for diferente de 0.

Quando o usuário digitar 0, o programa deve parar e mostrar a soma de todos os números digitados antes do zero.

Exemplo:

Digite um número: 10
Digite um número: 5
Digite um número: 8
Digite um número: 2
Digite um número: 0

Soma: 25'''

soma = 0
n =1
while n != 0:
    n = int(input("Insira um numero: "))
    soma += n
print(soma)
