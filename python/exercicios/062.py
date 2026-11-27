'''Exercício Python 62: Melhore o DESAFIO 61, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerrará quando ele disser que quer mostrar 0 termos.'''


termo = int(input('Insira o primeiro termo: '))
razao = int(input('Insira a razao: '))
numero_de_termos = 0

while numero_de_termos != 10:
    print(f'{termo} -> ', end='')
    termo += razao
    numero_de_termos += 1
print('pausa')

terrmos_a_mais = int(input('Quantos termos você quer mostrar a mais? '))

while terrmos_a_mais != 0:
    for c in range(terrmos_a_mais):
        print(f'{termo} -> ', end='')
        termo += razao
    terrmos_a_mais = int(input('\nQuantos termos você quer mostrar a mais? '))

   
print('fim')