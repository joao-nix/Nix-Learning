'''DESAFIO
048
Faça um programa que calcule a soma entre todos os números impares que 
São múltiplos de três a que se encontram no intervalo da 1 até 500.'''
soma = 0
for c in range(1,501):
    if c % 3 == 0:
        soma += c
print(soma)