'''AULA 09 Crie um programa que leia o nome completo de uma pessoa e mostre:
o nome com todas as letras maiusculas
o nome com todas letras minusculas
quantas letras ao todo sem considerar espaços
quantas letras tem o primeiro nome.'''

nome = str(input('Insira o seu nome completo: '))

print(f'{nome.upper()}\n{nome.lower()}')

letras = len(nome.replace(" ", ""))
print(f'Seu nome tem {letras} letras.')

separado = nome.split()
print(f'Seu primeiro nome tem {len(separado[0])} letras.')
