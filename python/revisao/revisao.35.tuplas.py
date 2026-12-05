'''Desafio 01 — Cadastro de linguagens

Crie uma tupla contendo cinco linguagens de programação.

Seu programa deverá:
1. Exibir todas as linguagens utilizando for.
2. Exibir a primeira linguagem.
3. Exibir a última linguagem.
4. Verificar quantas vezes "Python" aparece usando count().
5. Encontrar a posição de "Java" usando index().
6. Fazer o desempacotamento de uma tupla com três informações: nome, idade e linguagem favorita.'''

linguagens = ("Python", "Java", "Kotlin", "C", "C#")

for linguagem in linguagens:
    print(linguagem)

print(linguagens[0]) #primeira linguagem
print(linguagens[-1]) #ultima
print(linguagens.count("Python")) #vezes que aparece python
print(linguagens.index("Java")) #posição de java

#desempacotamentto

pessoa = ("Nix", 18, "Python")
nome, idade, linguagem = pessoa
print(nome)
print(idade)
print(linguagem)
