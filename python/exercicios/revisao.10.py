'''01/09/2026
5. Desafio final
Faça um programa que receba um número n e descubra quantos números entre 1 e n são divisíveis por 3 e 5 ao mesmo tempo.
Exemplo:
Digite n: 100
Existem 6 números divisíveis por 3 e 5.
Porque:
15, 30, 45, 60, 75, 90
Esse último já começa a juntar loop + condição + operador % + lógica.'''

numero = int(input('Insira um número: '))
divisiveis = 0
for c in range(1,numero+1):
    if c % 3 == 0 and c % 5 == 0:
        divisiveis += 1
print(f"de 1 até {numero} existem {divisiveis} numeros divisiveis por 3 e 5 ao mesmo tempo.")