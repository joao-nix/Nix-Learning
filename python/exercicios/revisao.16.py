'''02/09/2026
2. continue

Faça um for de 1 até 20, mas não imprima os números pares.

Obrigatoriamente use continue.

Resultado:

1
3
5
7
9
11
13
15
17
19'''

for c in range(1,21):
    if c % 2 == 0:
        continue
    print(c)
    