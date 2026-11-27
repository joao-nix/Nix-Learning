'''AULA 10 desenvolva um programa que leia o comprimento de tres retas
 e diga ao usuario se elas podem ou não formar um triângulo
'''

ld1 = float(input('Insira o primero lado: '))
ld2 = float(input('Insira o segundo lado: '))
ld3 = float(input('Insira o terceiro lado: '))

if ld1 < ld2 + ld3 and ld2 < ld1 + ld3 and ld3 < ld2 + ld1:
    print('É possivél formar um triângulo!')
else:
    print('Não é possivel formar um triângulo.')