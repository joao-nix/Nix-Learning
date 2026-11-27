#AULA 08 - um professor quer sortear um dos seus alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido.

from random import choice

name1 = input('Insira o nome do primeiro aluno: ')
name2 = input('Insira o nome do segundo aluno: ')
name3 = input('Insira o nome do terceiro aluno: ')
name4 = input('Insira o nome do quarto aluno: ')

lista = [name1, name2, name3, name4]
sorteado = choice(lista)

print(f'O aluno sorteado para apagar o quadro é o aluno {sorteado}.')
