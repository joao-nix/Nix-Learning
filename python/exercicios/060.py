'''Exercício Python 060: Faça um programa que leia um número qualquer e mostre o seu fatorial. Exemplo:
5! = 5 x 4 x 3 x 2 x 1 = 120 '''

numero = 1
total = 0
print('para sair do programa digite [ 0 ]')
while numero != 0:
    numero = int(input('Numero para fatorar: '))
    if numero ==0:
        print('o fatorial de 0 é 1.')
    else:
        total = numero
        for c in range (numero-1,0,-1):
            total *= c
            
        print(total)
