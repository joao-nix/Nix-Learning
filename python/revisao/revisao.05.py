'''01/09/2026
Exercício 5 — Um pouquinho mais interessante 👀
Faça um programa que receba um número e mostre a tabuada dele de 1 até 10.
Por exemplo, se o usuário digitar 7:
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70'''

numero = int(input("insira o numero qual deseja ver a tabuada: "))
for c in range(11):
    print(f"{numero} x {c} = {numero * c}")
