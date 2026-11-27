#AULA 08 - O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alinos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

from random import shuffle

aluno1 = input('Nome do primeiro aluno: ')
aluno2 = input('Nome do segundo aluno: ')
aluno3 = input('Nome do terceiro aluno: ')
aluno4 = input('Nome do quarto aluno: ')

lista = [aluno1, aluno2, aluno3, aluno4]
#usamos [] porque a funçao shuffle só reconhece lista, e listas usa-se [] nao ()

shuffle(lista)
#shuffle faz com que embaralhe a ordem dos nome e nao repita eles nos segproximos  sorteios
#outro detalhe importante, shuffle nao retorna nada, por isso, ele fica assim sem uma varival antes de sua funçao

print('A ordem de apresentação será: ')
print(f'1° {lista[0]}')
print(f'2° {lista[1]}')
print(f'3° {lista[2]}')
print(f'4° {lista[3]}')
