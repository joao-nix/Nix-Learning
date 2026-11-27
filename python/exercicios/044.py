'''aula 12
elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:

- a vista dinheiro/cheque: 10% de desconto
- a vista no cartao: 5% de desconto
- em até 2x no cartao preço normal
- 3x ou mais no cartâo: 20% de juros
'''
preco = float(input('Preço do produto: '))
print('1 - a vista dinheiro/cheque\n2 - a vista no cartao\n3 - em até 2x no cartao \n4 - 3x ou mais no cartão')
condicao = int(input('Insira o número referente a condição de pagamento: '))

if condicao == 1:
    print(preco - (preco * 0.10))
elif condicao == 2:
    print(preco - (preco * 0.05))
elif condicao == 3:
    print(preco)
elif condicao == 4:
    print(preco + (preco * 0.20))
else:
    print('\033[31mERRO! POR FAVOR INSIRA UM DOS NÚMEROS ACIMA.')