'''Exercício Python 077: Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.'''

palavras = ('banana', 'elefante', 'sol', 'computador', 'lua', 'programacao', 'gato', 'universidade', 'paz', 'chocolate')

for palavra in palavras:
    print(f'{palavra}: ', end='')
    for letra in palavra:
        if letra in 'aeiou':
            print(letra, end=' ')
    print()
