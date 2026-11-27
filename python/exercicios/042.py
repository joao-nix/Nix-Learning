'''aula 12
Refaça o desafio 035 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
- equilatero: todos os lados iguais
- isósceles: dois lados iguais  
- escaleno: todos os lados diferentes
'''
ld1 = float(input('Insira o primero lado: '))
ld2 = float(input('Insira o segundo lado: '))
ld3 = float(input('Insira o terceiro lado: '))

if ld1 < ld2 + ld3 and ld2 < ld1 + ld3 and ld3 < ld2 + ld1:
    print('É possivél formar um triângulo!')
    if ld1 == ld2 and ld1 == ld3:
        print('E esse triângulo será equilatero.')
    elif ld1 == ld2 or ld1 == ld3 or ld2 == ld3:
        print('E esse triângulo será isósceles')
    else:
        print('E esse triângulo será escaleno.')
else:
    print('Não é possivel formar um triângulo.')