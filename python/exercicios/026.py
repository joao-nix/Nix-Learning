'''faça um programa que leia uma frase pelo teclado e mostre:
quantas vezes aparece a letra a
em que posição ela aparece a primeira vez.
em que posição ela aprece a última vez'''

frase = input('Insira uma frase: ').strip().upper()
print(f'Há {frase.count('A')} letras a nessa frase.')
print(f'A letra "a" aparece pela primeira vez na posição {frase.find('A')+1}.')
print(f'E pela ultima vez na posição {frase.rfind('A')+1}.')