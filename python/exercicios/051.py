'''DESAFIO
O51
Desenvolva um programa que leia o primeiro termo a a razão de uma PA. 
No final. mostre os 10 primeiros termos dessa progressão.'''
termo = float(input('Insira o primeiro termo: '))
razao = float(input('Insira a razao: '))

for c in range(1,11):
    print(termo)
    termo += razao

