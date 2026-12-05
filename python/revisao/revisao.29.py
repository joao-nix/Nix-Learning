'''10/09/2026 21.32 - 21.37
Desafio 2 — Lista de notas

Crie:

notas = [7.5, 4.0, 9.5, 6.0, 8.0, 5.5]

Faça o programa:

Ordenar as notas da menor para a maior
Mostrar a lista
Ordenar da maior para a menor
Mostrar novamente
Encontrar quantas vezes aparece a nota 8.0 usando .count()
Descobrir em qual posição está a nota 9.5 usando .index()
⚠️ Não use:
min()
max()

Nem precisa de for ainda.'''

notas = [7.5, 4.0, 9.5, 6.0, 8.0, 5.5]
notas.sort()
print(notas)
notas.sort(reverse=True)
print(notas)
print(notas.count(8))
print(notas.index(9.5))


