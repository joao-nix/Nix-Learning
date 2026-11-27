'''AULA 10 FAÇA um program que leia tres numeros e mostre qual é o maior e qual o menor.'''
a = float(input('Insira o 1º número: '))
b = float(input('Insira o 2º número: '))
c = float(input('Insira o 3º número: '))

if a >= b and a >= c:
    maior = a
else:
    if b >= a and b >= c:
        maior = b
    else:
        maior = c
        
if a <= b and a <= c:
    menor = a
else:
    if b <= a and b <= c:
        menor = b
    else:
        menor = c

print(f'O maior numero é {maior}\nO menor número é {menor}')