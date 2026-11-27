'''10/09/2026 21.10-21.20
Desafio 1 — Manipulando uma lista

Comece com:

numeros = [10, 20, 30, 40, 50]

Faça um programa que:

Mostre o primeiro número
Mostre o último número
Troque 30 por 100
Adicione 60 no final
Adicione 5 no início usando insert()
Remova o 40 usando remove()
Remova o último elemento usando pop()
Mostre a lista final

Não precisa de input() ainda.

Quero que você faça manipulando diretamente a lista.'''

numeros = [10, 20, 30, 40, 50]
print(f"Primeiro número = {numeros[0]}\n")
print(f"Ultimo numero = {numeros[-1]}\n")
numeros[2] = 100
print(f"Número alterado virou = {numeros[2]}\n")
numeros.append(60)
print(f"Ultimo n da lista tem que ser 60.. ele é... = {numeros[-1]}\n")
numeros.insert(0, 5)
print(f"insert = {numeros[0]}\n")
numeros.remove(40)
print(numeros)#ver a falta do 40
numeros.pop(-1)
print(numeros)#ver a falta do ultimo
