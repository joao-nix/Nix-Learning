'''aula 12
crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem de acordo com a média atingida:
-Média abaixo de 5 REPROVADO
-Média entre 5 e 6.9 RECUPERAÇÃO
-Média 7.0 ou superior APROVADO
'''
aluno = str(input('Nome do aluno: '))
n1 = float(input('Nota 1: '))
n2 = float(input('Nota 2: '))
media = (n1 + n2) / 2

if media <5:
    print(f'{aluno} REPROVADO!')
elif media >= 5 and media <= 6.9:
    print(f'{aluno} RECUPERAÇÃO!')
else:
    print(f'{aluno} APROVADO!')
