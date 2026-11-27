'''aula 10 faça um program que leia um ano qualquer e mostre se ele é BISSEXTO
'''
ano = int(input('Insira um ano para checarmos se é bissexto: '))
if ano % 4 == 0:
    if ano % 100 != 0 or ano % 400 == 0:
        print(f'O ano de {ano} é bissexto!')
    else:
        print(f'O ano de {ano} não é bissexto.')
