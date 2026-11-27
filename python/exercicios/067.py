'''Exercício Python 67: Faça um programa que mostre a tabuada de vários números, 
um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.'''
numero = 0
while True:
    numero = int(input('Digite um npumero para ver a tabuada: '))

    if numero <0:
        break

    for c in range(0,11):
        print(f'{numero} x {c} = {numero * c}')
    
print('Não posso executar a tabuada para números negativos.')
