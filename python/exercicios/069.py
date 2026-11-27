'''Exercício Python 69: Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar. 
No final, mostre:
A) quantas pessoas tem mais de 18 anos.

B) quantos homens foram cadastrados.

C) quantas mulheres tem menos de 20 anos.'''

pessoas_mais_18 = 0
homens = 0
mulheres_menos_20 = 0

while True:
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Sexo [F/M]: ')).strip().upper()[0]
    if sexo == 'F':
        if idade < 20:
            mulheres_menos_20 += 1
    if idade >18:
        pessoas_mais_18 += 1
    if sexo == "M":
        homens += 1
    deseja_continuar = str(input('Deseja continuar a cadastrar? [S/N] ')).strip().upper()[0]
    if deseja_continuar == 'N':
        break
print(f'Dentre as pessoas cadastradas {pessoas_mais_18} tem mais de 18 anos.\nForam cadastrados {homens} homens.\nE foram cadastradas {mulheres_menos_20} mulheres com menos de 20 anos.')
