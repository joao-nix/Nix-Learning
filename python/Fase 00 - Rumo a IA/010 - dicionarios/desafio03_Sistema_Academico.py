'''Seus objetivos:
1. Exibir o nome de cada estudante e sua idade.
2. Exibir somente as notas.
3. Adicionar João, com idade 18 e nota 9.5.
4. Atualizar a nota de Pedro para 7.2.
5. Calcular a média geral dos estudantes.
6. Encontrar o estudante com a maior nota.
7. Exibir apenas os estudantes aprovados (nota maior ou igual a 7).
Desafio extra: adicionar uma chave "curso" dentro de cada estudante e depois exibir essa informação no for.'''

estudantes = {
    "Carlos": {
        "idade": 20,
        "nota": 8.5
    },
    "Mariana": {
        "idade": 21,
        "nota": 9.2
    },
    "Pedro": {
        "idade": 19,
        "nota": 6.8
    },
    "Ana": {
        "idade": 20,
        "nota": 7.5
    }
}

#exibir nomes e idades
for nome, dados in estudantes.items():
    print(f"Estudante: {nome}")
    print(f"Idade: {dados['idade']}")

#exibir somente as notas
for nome, dados in estudantes.items():
    print(f"nota = {dados['nota']}")

#adicionando joao
estudantes["João"] = {
    "idade": 18,
    "nota": 9.5
}

#atualizando pedro
estudantes["Pedro"]["nota"] = 7.2

#media geral
total_notas = 0
total_alunos = 0
estudante_maior_nota = "a"
maior_nota = 0
aprovados = []

print("\nEstudantes e suas respectivas notas:")
for nome, dados in estudantes.items():
    print(f"Estudante: {nome}")
    print(f"nota = {dados['nota']}")

    total_alunos += 1
    total_notas += dados["nota"]

    if dados["nota"] > maior_nota:
        maior_nota = dados["nota"]
        estudante_maior_nota = nome
    if dados["nota"] >= 7:
        aprovados.append(nome)

print(f"\nA média geral foi de: {total_notas/total_alunos:.2f}")
print(f"Estudante com a maior nota: {estudante_maior_nota} com {maior_nota}")
print("\nEstudantes que foram aprovados:")

for aprovado in aprovados:
    print(aprovado)
