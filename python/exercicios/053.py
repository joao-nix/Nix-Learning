'''53 crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.'''
frase = str(input("frase: "))
frase_sem_esoaco = frase.replace(" ", "")
if frase_sem_esoaco == frase_sem_esoaco[::-1]:
    print('Temos um palíndromo!')
else:
    print('Não é um palíndromo.')

