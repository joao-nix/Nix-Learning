#AULA 07 - faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessaria para pintá-la, sabendo que cada litro de tinta pinta uma área de 2m^2

larg = float(input('Qual a largura da parede em metros? '))
alt = float(input('Qual a altura da parede em metros? '))
area = larg * alt
qtinta = area / 2
print(f'Em sua parede de {larg} metros de largura e {alt} metros de altura você irá precisar de {qtinta} litros de tinta para pinta-la por inteira.')