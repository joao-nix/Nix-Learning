#AULA 08 - Faça um program que leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retângulo, calcule e mostre o comprimento da hipotenusa.

import math
cat1 = float(input('Insira o cateto 1 do triângulo retângulo: '))
cat2 = float(input('Insira o cateto 2 do triângulo retângulo: '))
hipotenusa = math.hypot(cat1, cat2)
print(f'A hipotenusa do triângulo retângulo é {hipotenusa:.2f}.')
