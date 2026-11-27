'''Exercício Python 55: Faça um programa que leia o peso de cinco pessoas. 
No final, mostre qual foi o maior e o menor peso lidos.'''

'''primero declarar variavel pro menor e pro maior peso.
    depois criar um laço pra perguntar os pesos e a cada reptição
    se maior que o peso anterior o peso atual se torna a variavel
    o mesmo com o menor.'''


menor = float(input('Insira o peso: '))
maior = menor

for c in range (0,4):
    peso = float(input('Insira o peso: '))
    if peso > maior:
        maior = peso
    elif peso < menor:
        menor = peso
print(f'O maior peso foi {maior}Kg.\nO menor peso foi {menor}Kg.')
