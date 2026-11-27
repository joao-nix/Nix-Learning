'''
Desenvolva um programa que pergunte a distancia de uma viagem em km. calcule o preço da passagem,
cobrando 0.50 por km para viagend de ate 200km e 0.45 reais para viagens mais longas '''

nome = input('Insira seu nome para acessar o sistema e calcular o valor da sua passagem: ')
distancia = float(input(f'Muito bem {nome}, agora diga-nos qual a distancia em km que pretende viajar: '))
if distancia <= 200:
    print(f'{nome}, você irá pagar R$ {distancia * 0.50:.2f} pela passagem.')
else:
    print(f'{nome}, você irá pagar R$ {distancia * 0.45:.2f} pela passagem.')