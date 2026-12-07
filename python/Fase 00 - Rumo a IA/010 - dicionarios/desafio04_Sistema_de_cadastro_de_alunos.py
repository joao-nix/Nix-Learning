'''Crie um dicionário chamado turma, contendo pelo menos 4 alunos. Cada aluno deve ter:
- idade
- nota
- curso
Seu programa deverá:
1. Exibir o nome de todos os alunos.
2. Exibir os dados completos de cada aluno.
3. Adicionar um novo aluno.
4. Atualizar a nota de um aluno existente.
5. Remover um aluno do cadastro.
6. Calcular a média das notas da turma.
7. Encontrar o aluno com a maior nota.
8. Exibir somente os alunos aprovados (nota maior ou igual a 7).
Desafio extra: contar quantos alunos estão cadastrados em cada curso.'''

#0
turma = {}

for c in range(4):
    nome = input("Nome do aluno: ")
    idade = int(input("Idade: "))
    nota = float(input("Nota: "))
    curso = input("Curso: ")

    turma[nome] = {
        "idade": idade,
        "nota": nota,
        "curso": curso
    }

#1
#exibir nomes
for nome, dados in turma.items():
    print(f"Aluno: {nome}")

#2
#exibir dados completos
for nome, dados in turma.items():
    print(f"Aluno: {nome}")
    print(f"Idade: {dados['idade']}")
    print(f"Nota: {dados['nota']}")
    print(f"Curso: {dados['curso']}")

#3 adicionar novo aluno
turma["João"] = {
    "idade": 18,
    "nota": 10,
    "curso": 'Adm'
}

#4
turma["João"]["nota"] = 8

#5
turma.pop("João")

#6
#media geral
total_notas = 0
total_alunos = 0
estudante_maior_nota = "a"
maior_nota = 0
aprovados = []

for nome, dados in turma.items():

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
