'''Exercício Python 65: Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos. 
O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.'''

media = 0
maior = 0
numero_de_numeros = 0
total = 0
menor = 999999999
continuar = 'S'
numero = 0

while continuar == 'S':
    numero = int(input('Digite um número: '))
    if numero < menor:
        menor = numero
    if numero > maior:
        maior = numero
    total += numero
    numero_de_numeros += 1
    continuar = str(input('Quer continuar? [S/N]')).strip().upper()[0]
media = total / numero_de_numeros
print(f'Você digitou {numero_de_numeros} e a média foi de {media:.2f}\nO maior valor foi {maior} e o menor foi {menor}.')


