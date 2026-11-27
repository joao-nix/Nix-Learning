#AULA 07 - escreva um programa que leia um valor em metros e o exiba convertido em centimetros e milimetros.

metros = float(input('Insira o valor em metros que deseja converter: '))
cent = metros * 100
mil = metros * 1000
print(f'{metros} metros em centímetros é {cent} centimetros e em milimetros é {mil}.')
