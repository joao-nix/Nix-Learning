'''Desafio 01 — Analisador de notas
Imagine que estamos desenvolvendo uma ferramenta para analisar o desempenho de um estudante.

Você recebeu uma lista com as notas de uma prova:
notas = [7.5, 8.0, 5.5, 9.0, 4.0, 6.5, 10.0]
Seu objetivo é desenvolver um programa que analise essas notas.
Requisitos
Seu programa precisa:
1. Percorrer a lista e exibir todas as notas.
2. Calcular a média das notas.
3. Identificar a maior e a menor nota.
4. Contar quantos alunos foram aprovados (nota maior ou igual a 7).
5. Criar uma nova lista contendo apenas as notas dos aprovados.
Regras
- Utilize for.
- Utilize listas.
- Utilize condicionais (if).
- Não utilize bibliotecas externas.
- Não procure uma solução pronta. Quero ver sua lógica!'''


notas = [7.5, 8.0, 5.5, 9.0, 4.0, 6.5, 10.0]

aprovados = 0
soma = 0
aprovadoslista = []

print("Notas dos alunos:\n")

for nota in notas:
    print(f"{nota}")
    soma += nota
    if nota >= 7:
        aprovados += 1
        aprovadoslista.append(nota)

#calculo da media
media = soma / (len(notas))
maiornota = max(notas)
menornota = min(notas)

print(f'A média da sala foi de {media:.2f}\nForam aprovados {aprovados} alunos, e suas notas foram:\n')

for nots in aprovadoslista:
    print(f"{nots}")

