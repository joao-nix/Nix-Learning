'''aula 12
escreva um program aque leie dois numeros inteiros e compare-os, mostrando na tela uma mensagem:
- o primeiro valor é maior
- o segundo valor é maior
- nao existe valor maior, os dois sao iguais
'''
n1 = int(input('insira um número inteiro: '))
n2 = int(input('Insira o segundo número inteiro: '))

if n1 > n2:
    print(f'{n1} é maior que {n2}.')
elif n2 > n1:
    print(f'{n2} é maior que {n1}.')
else:
    print('Não existe valor maior ou menor, os dois são iguais!')