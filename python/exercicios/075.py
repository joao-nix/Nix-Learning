'''Exercício Python 075: Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
A) Quantas vezes apareceu o valor 9.

B) Em que posição foi digitado o primeiro valor 3.

C) Quais foram os números pares.'''
lista = ()

for c in range(4):
    valor = int(input('insira um valor: '))
    lista = lista + (valor,)
print(f'o valor 9 apareceu {lista.count(9)} vezes')
print(f'o valor 3 foi digitado na posição {lista.index(3)+1}')
print(f'\n{lista}')
print(f'os números pares da lista acima foram:\n')


for valor in lista:
    if valor % 2 == 0:
        print(valor)