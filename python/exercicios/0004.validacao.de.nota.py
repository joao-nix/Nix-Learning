nota1 = float(input("Escreva a primeira nota do aluno: "))
while nota1 < 0 or nota1 >10:
    nota1 = float(input("Escreva a primeira nota do aluno: "))

nota2 = float(input("Escreva a segunda nota do aluno: "))
while nota2 < 0 or nota2 >10:
    nota2 = float(input("Escreva a segunda nota do aluno: "))

media = (nota1 + nota2) / 2
print(f'media = {media}')

