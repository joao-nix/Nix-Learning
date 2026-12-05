'''Desafio 02 — Gerenciador de estudantes
Você recebeu o seguinte dicionário:
estudantes = {
    "Carlos": 8.5,
    "Mariana": 9.2,
    "Pedro": 6.8,
    "Ana": 7.5,
    "Lucas": 5.9
}
Cada chave representa o nome de um estudante e cada valor representa sua nota.
Seus objetivos
1. Exibir todos os nomes utilizando keys().
2. Exibir todas as notas utilizando values().
3. Exibir nome e nota utilizando items().
4. Adicionar um estudante chamado "João" com nota 9.5, usando update().
5. Atualizar a nota de "Pedro" para 7.2, também usando update().
6. Verificar se "Mariana" existe no dicionário.
7. Calcular a média das notas.
8. Encontrar o estudante com a maior nota.
'''

estudantes = {
    "Carlos": 8.5,
    "Mariana": 9.2,
    "Pedro": 6.8,
    "Ana": 7.5,
    "Lucas": 5.9
}

total_notas = 0
qbtd_aluno = 0
media = 0
maior_nota = 0
aluno_maior = "a"

for nomes in estudantes.keys():
    print(nomes)

for notas in estudantes.values():
    print(notas)

for nomes, notas in estudantes.items():
    print(nomes, notas)
    total_notas += notas
    qbtd_aluno += 1
    if notas > maior_nota:
        maior_nota = notas
        aluno_maior = nomes

estudantes.update({
    "João": 9.5,
    "Pedro": 7.2
})

if "Mariana" in estudantes:
    print("O nome existe no dicionario!")
else:
    print('O nome nao existe')

media = total_notas / qbtd_aluno

print(f"A média geral foi {media}")
print(f"O estudante com a maior nota foi {aluno_maior}, com uma nota de {maior_nota}")

#joao nao entrou no calculo pois foi acrescentado depois do laço