'''Exercício Python 080: Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada na tela.
'''
lista = list()
valor = 0
for c in range(0,5):
    valor = int(input('Insira um valor para a lista: '))
    for numero_presente_na_lista in range(len(lista)):
        if valor < lista[numero_presente_na_lista]:
            lista.insert(numero_presente_na_lista, valor)
            break
    else:
        lista.append(valor)
print(lista)