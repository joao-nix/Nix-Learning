#AULA 07 - Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média.

aluno = input('Olá professor! Qual aluno deseja ver a média? ')
n1 = float(input(f'Insira a primeira nota do aluno {aluno}: '))
n2 = float(input(f'Insira a segunda nota: '))
media = (n1 + n2) / 2
print(f'Caro docente, a média do aluno {aluno} é {media}.')