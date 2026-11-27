#faça um programa que leia algo teclado e mostre na tela o seu tipo primitivo e todas as informações possiveis sobre ele. AULA 06

a = input('Digite algo: ')
print('o tipo primitivo desse valor é', type(a))
print('Só tem espaços? ', a.isspace())
print('é um npumero? ', a.isnumeric())
print('é alfabetico? ', a.isalpha())
print('é alfanumerico? ', a.isalnum())
print('Esta em maiusculo? ', a.isupper())
print('esta em minusculo? ', a.islower())
print('Está capitalizada? ', a.istitle())
