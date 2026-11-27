'''Exercício Python 079: Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. 
No final, serão exibidos todos os valores únicos digitados, em ordem crescente. 
'''

lista = list()
valores = 0
print('digite 000 para parar o programa\n')
while True:
    valores = int(input('Insira um valor para a lista: '))
    if valores == 000:
        break
    if valores not in lista:
        lista.append(valores)
lista.sort()
print(lista)