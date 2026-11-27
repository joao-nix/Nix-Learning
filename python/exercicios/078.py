'''Exercício Python 078: Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista. 
'''
valores = list()
for c in range(0,5):
    valores.append(int(input('Insira um valor para a lista: ')))

print(f'o maior valor encontrado foi {max(valores)} e ele esta na {valores.index(max(valores))+1}º posição')
print(f'o menor valor encontrado foi {min(valores)} e ele esta na {valores.index(min(valores))+1}º posição')


