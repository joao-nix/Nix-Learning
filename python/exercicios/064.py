'''Exercício Python 64: Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, 
que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).'''

soma_total_dos_numeros = 0
quantos_numeros_digitados = 0
numero = int(input('Insira um nímero [999 para parar o programa]: '))

while numero != 999:
    if numero != 999:
        soma_total_dos_numeros = soma_total_dos_numeros + numero
        quantos_numeros_digitados += 1
    numero = int(input('Insira um nímero [999 para parar o programa]: '))

print(f'Você digitou {quantos_numeros_digitados} números e a soma entre eles foi {soma_total_dos_numeros}.')
    