'''Exercício Python 73: Crie uma tupla preenchida com os 20 primeiros colocados da 
Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
a) Os 5 primeiros times.

b) Os últimos 4 colocados.

c) Times em ordem alfabética.

d) Em que posição está o time da Chapecoense.'''

colocados = ('Palmeiras', 'Flamengo', 'Fluminense', 'Athletico Paranaense', 'São Paulo',
 'Bragantino', 'Coritiba', 'Bahia', 'Botafogo', 'Atlético-MG', 'Internacional', 'Vasco da Gama',
  'Cruzeiro', 'EC Vitoria', 'Gremio', 'Santos', 'Corinthians', 'Remo', 'Mirassol', 'Chapecoense')

print('------------------------------Colocação Brasileirao------------- -------')
print('-------------------digite "a" para ver Os 5 primeiros times.------------')
print('-------------------digite "b" Os últimos 4 colocados.-------------------')
print('-------------------digite "c" Times em ordem alfabética.----------------')
print('-------------------digite "d" Em que posição está o time da Chapecoense-')
print('-------------------digite "s" para encerrar---------------------------\n')



while True:
    resposta = str(input('o que deseja: ')).strip().upper()[0]
    if resposta == 'S':
        break
    while resposta not in ('A', 'B', 'C', 'D'):
        resposta = str(input('Opção invalido. Insira novamente: '))
    if resposta == 'A':
        print(colocados[0:5])
    if resposta == 'B':
        print(colocados[-4:])
    if resposta == 'C':
        print(sorted(colocados))
    if resposta == 'D':
        print(f'{colocados.index("Chapecoense")+1}º lugar')