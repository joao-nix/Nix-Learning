'''Exercício Python 076: Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência. 
No final, mostre uma listagem de preços, organizando os dados em forma tabular.'''
import time
produtos = ('arroz', '5.99', 'feijão', '8.50', 'macarrão', '3.76')

print(f'{"Produto":<15} {"Preço":>10}')
print(f'{"==============":<15} {"==============":>10}')

for c in range(0, len(produtos), 2):
    print(f'{produtos[c]:<15} R${float(produtos[c+1]):>10.2f}')
    time.sleep(1)
    