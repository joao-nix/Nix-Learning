'''crie um programa que leia o nome de uma pessoa e diga se ela tem "silva" no nome '''

nome = input('Insira o seu nome completo: ').strip().upper()
if 'SILVA' in nome:
    print('Você possúi Silva no nome.')
else:
    print('Você não possúi Silva no nome.')