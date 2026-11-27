'''Exercício Python 082: Crie um programa que vai ler vários números e colocar em uma lista. 
Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. 
Ao final, mostre o conteúdo das três listas geradas.
'''
valores = list()
pares = list()
impares = list()

while True:
    n = int(input('Insira um valor para a lista: '))
    valores.append(n) #append fora da estrutura de condição pois ela sempre acontece

    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
        
# usuário pode digitar letras; força entrada válida
    resposta = input("Voce deseja continuar? [S/N]").strip().upper()
    while resposta == '':
            resposta = input("Insira uma das opções![S/N]").strip().upper()
    resposta = resposta[0]

    while resposta not in "SN":
        resposta = input("ERRO! continuar? [S/N]").strip().upper()[0]
    if resposta == 'N':
        break

print(f'\nLista principal:\n{valores}\nLista Pares:\n{pares}\nLista Impares:\n{impares}')
