'''Exercício Python 059: Crie um programa que leia dois valores e mostre um menu na tela:

[ 1 ] somar

[ 2 ] multiplicar

[ 3 ] maior

[ 4 ] novos números

[ 5 ] sair do programa

Seu programa deverá realizar a operação solicitada em cada caso.
'''
escolha_do_menu = 0
#variavel para receber o número da operaçõa escolhido pelo usuario

while escolha_do_menu != 5:
    n1 = float(input('Primeirio valor: '))
    n2 = float(input('Segundo valor: '))

    print('[ 1 ] soma\n[ 2 ] multiplicar\n[ 3 ] maior\n[ 4 ] novos números\n[ 5 ] sair do programa\n')
    escolha_do_menu = int(input('>'))
    if escolha_do_menu ==1:
       print(n1 + n2) 
    elif escolha_do_menu == 2:
        print(n1*n2)
    elif escolha_do_menu == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print(f'enttre {n1} e {n2}, o maior é {maior}.')
    elif escolha_do_menu == 4:
        print('Insira os números novamente: ')
    elif escolha_do_menu==5:
        print('Programa sera finalizado.')
    else:
        print('Opção invalida, tente novamente...')
print('fim...')
