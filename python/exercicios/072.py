#lanche = ('hamburguer', 'suco', 'pizza', 'pudim')
'''Exercício Python 72: Crie um programa que tenha uma dupla totalmente preenchida com uma contagem por extenso, 
de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.'''

contagem = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 
    'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 
    'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 
    'dezessete', 'dezoito', 'dezenove', 'vinte')

print('------------------------NUMERO EM EXTENSO------------------------')
print('-------------------digite "999" para encerrar-------------------\n')

while True:
    numero = int(input('Insira um numero de 0 a 20: '))
    if numero == 999:
        break
    while numero >20 or numero <0:
        numero = int(input('Número incorreto. Insira um numero de 0 a 20: '))
    print(contagem[numero])
