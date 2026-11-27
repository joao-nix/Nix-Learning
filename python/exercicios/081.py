'''Exercício Python 081: Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre:
A) Quantos números foram digitados.
B) A lista de valores, ordenada de forma decrescente.
C) Se o valor 5 foi digitado e está ou não na lista.'''

lista = list()
valor = 0
numeros_digitados = 0

print('digite 0 para parar o programa')
while True:
    valor = int(input('Insira um valor para a lista: '))
    if valor == 0:
        break
    else:
        lista.append(valor)
        numeros_digitados +=1
print(f"Você criou a seguinte lista:\n{lista}\n")
lista.sort(reverse=True)
print(f'\nForam digitados {numeros_digitados} números.\nA lista ordenada de forma decrescente é:\n{lista}')
if 5 in lista:
    print(f'O valor de 5 está na lista e foi encontrado primeiramente na posição {lista.index(5)+1}')
else:
    print('O valor de 5 nao esta na lista.')

