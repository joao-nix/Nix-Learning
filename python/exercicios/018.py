#AULA 08 - faça um program que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.

from math import radians, sin, cos, tan
angulo = float(input('Insira um ângulo: '))
rad = radians(angulo)

sen = sin(rad)
cos = cos(rad)
tan = tan(rad)

print(f'O seno de {angulo} é {sen:.2f}. \nO seu cosseno é {cos:.2f}.\nE sua tangente é {tan:.2f}.')